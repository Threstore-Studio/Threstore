"""支付网关模块：微信支付（Native 扫码）与支付宝（当面付）下单、回调验签。

设计要点：
- 支付配置由管理员在后台填入（商户号、密钥、回调域名），读取自 app 的 get_json_setting。
- test_mode（默认开启）：无需真实商户号即可完成本地模拟支付，便于演示与验收；
  真实收款时管理员关闭测试模式并填写商户信息，本模块会走真实下单与回调验签。
- 本模块只负责「生成支付凭据」与「验签回调」，不直接操作业务数据库，
  到账/发货由 app.py 的回调路由完成，职责分离。

依赖：requests、qrcode、cryptography（均已随环境提供）。
"""
import base64
import hashlib
import hmac
import json
import os
import time
import uuid
from urllib.parse import urlencode

import requests

# 微信支付 v2 统一下单与订单查询地址（沙箱与生产由调用方决定网关是否可达）。
WX_UNIFIED_ORDER = "https://api.mch.weixin.qq.com/pay/unifiedorder"
WX_ORDER_QUERY = "https://api.mch.weixin.qq.com/pay/orderquery"
# 支付宝当面付（当面付扫码）网关。
ALIPAY_GATEWAY = "https://openapi.alipay.com/gateway.do"


def _nonce():
    """生成随机字符串，用于支付网关的 nonce_str。"""
    return uuid.uuid4().hex[:16]


def wx_sign(params, key):
    """微信支付 v2 签名：参数按 key 排序拼接后 MD5（HMAC-SHA256 亦可，此处用 MD5 兼容 v2）。"""
    text = "&".join("{}={}".format(k, params[k]) for k in sorted(params) if params[k] not in ("", None) and k != "sign")
    text += "&key=" + key
    return hashlib.md5(text.encode("utf-8")).hexdigest().upper()


def _dict_to_xml(params):
    """把参数字典序列化成微信支付要求的 XML。"""
    parts = ["<xml>"]
    for k, v in params.items():
        parts.append("<{0}>{1}</{0}>".format(k, v))
    parts.append("</xml>")
    return "".join(parts)


def _xml_to_dict(xml):
    """把微信回调 XML 解析成字典。"""
    import xml.etree.ElementTree as ET
    root = ET.fromstring(xml)
    return {child.tag: child.text or "" for child in root}


def wx_unified_order(cfg, order_no, amount_cents, subject, notify_url, client_ip="127.0.0.1"):
    """微信 Native 统一下单，返回 (code_url, err_msg)。

    code_url 是可生成二维码的支付链接；失败时 code_url 为空并给出原因。
    """
    params = {
        "appid": cfg.get("wechat_appid", ""),
        "mch_id": cfg.get("wechat_mchid", ""),
        "nonce_str": _nonce(),
        "body": subject,
        "out_trade_no": order_no,
        "total_fee": int(amount_cents),
        "spbill_create_ip": client_ip,
        "notify_url": notify_url,
        "trade_type": "NATIVE",
    }
    key = cfg.get("wechat_key", "")
    if not all([params["appid"], params["mch_id"], key, notify_url]):
        return "", "微信支付商户信息未配置完整"
    params["sign"] = wx_sign(params, key)
    try:
        resp = requests.post(WX_UNIFIED_ORDER, data=_dict_to_xml(params).encode("utf-8"), timeout=15)
        result = _xml_to_dict(resp.text)
        if result.get("return_code") == "SUCCESS" and result.get("result_code") == "SUCCESS":
            return result.get("code_url", ""), ""
        return "", result.get("return_msg") or result.get("err_code_des") or "微信下单失败"
    except Exception as exc:  # 网络/证书等异常统一转成可读错误
        return "", "微信支付请求失败：{}".format(exc)


def wx_verify_notify(cfg, xml_body):
    """校验微信支付回调签名，成功返回通知字典，失败返回 None。"""
    try:
        data = _xml_to_dict(xml_body)
    except Exception:
        return None
    sign = data.pop("sign", "")
    if wx_sign(data, cfg.get("wechat_key", "")) != sign:
        return None
    return data


def _rsa_sign(private_key_pem, text):
    """用支付宝应用私钥做 RSA2(SHA256withRSA) 签名，返回 base64 字符串。"""
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import padding
    # 兼容「带 PEM 头」与「纯 base64 密钥」两种录入方式。
    if "PRIVATE KEY" in private_key_pem:
        key = serialization.load_pem_private_key(private_key_pem.encode("utf-8"), password=None)
    else:
        raw = "".join(private_key_pem.split())
        der = base64.b64decode(raw)
        key = serialization.load_der_private_key(der, password=None)
    signature = key.sign(text.encode("utf-8"), padding.PKCS1v15(), hashes.SHA256())
    return base64.b64encode(signature).decode("utf-8")


def _rsa_verify(public_key_pem, text, signature_b64):
    """用支付宝公钥验签，返回布尔值。"""
    try:
        from cryptography.hazmat.primitives import hashes, serialization
        from cryptography.hazmat.primitives.asymmetric import padding
        if "PUBLIC KEY" in public_key_pem:
            key = serialization.load_pem_public_key(public_key_pem.encode("utf-8"))
        else:
            raw = "".join(public_key_pem.split())
            der = base64.b64decode(raw)
            key = serialization.load_der_public_key(der)
        key.verify(base64.b64decode(signature_b64), text.encode("utf-8"),
                   padding.PKCS1v15(), hashes.SHA256())
        return True
    except Exception:
        return False


def _alipay_sign_str(params, exclude=("sign", "sign_type")):
    """构造支付宝待签名字符串：按 key 排序的 key=value 串。"""
    items = sorted((k, v) for k, v in params.items() if k not in exclude and v not in ("", None))
    return "&".join("{}={}".format(k, v) for k, v in items)


def ali_precreate(cfg, order_no, amount_yuan, subject, notify_url):
    """支付宝当面付预下单，返回 (qr_code, err_msg)。金额单位为元。"""
    appid = cfg.get("alipay_appid", "")
    priv = cfg.get("alipay_private_key", "")
    if not all([appid, priv, notify_url]):
        return "", "支付宝商户信息未配置完整"
    biz = {
        "out_trade_no": order_no,
        "total_amount": "{:.2f}".format(amount_yuan),
        "subject": subject,
    }
    params = {
        "app_id": appid,
        "method": "alipay.trade.precreate",
        "format": "JSON",
        "charset": "utf-8",
        "sign_type": "RSA2",
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "version": "1.0",
        "notify_url": notify_url,
        "biz_content": json.dumps(biz, ensure_ascii=False, separators=(",", ":")),
    }
    try:
        params["sign"] = _rsa_sign(priv, _alipay_sign_str(params))
    except Exception as exc:
        return "", "支付宝签名失败：{}".format(exc)
    try:
        resp = requests.get(ALIPAY_GATEWAY, params=params, timeout=15)
        data = resp.json()
        node = data.get("alipay_trade_precreate_response", {})
        if node.get("code") == "10000" and node.get("qr_code"):
            return node["qr_code"], ""
        return "", node.get("sub_msg") or node.get("msg") or "支付宝下单失败"
    except Exception as exc:
        return "", "支付宝支付请求失败：{}".format(exc)


def ali_verify_notify(cfg, form_dict):
    """校验支付宝异步通知签名，成功返回参数字典，失败返回 None。"""
    data = dict(form_dict)
    sign = data.pop("sign", "")
    pub = cfg.get("alipay_public_key", "")
    if not pub or not sign:
        return None
    if not _rsa_verify(pub, _alipay_sign_str(data), sign):
        return None
    return data


def make_qr_png(text):
    """把支付链接/码内容生成 PNG 字节，供前端展示二维码。"""
    import io
    import qrcode
    img = qrcode.make(text, box_size=8, border=2)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()
