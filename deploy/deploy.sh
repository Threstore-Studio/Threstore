#!/usr/bin/env bash
#
# Threstore 生产部署脚本：Gunicorn + systemd + Nginx + ufw + 可选 Certbot HTTPS
# 用法： sudo bash deploy/deploy.sh
# 可选环境变量：
#   DOMAIN=game.example.com  EMAIL=admin@example.com  sudo -E bash deploy/deploy.sh
#   APP_DIR=/var/www/threstore  WORKERS=4  REPO_URL=https://github.com/...
#
set -euo pipefail

APP_DIR="${APP_DIR:-/var/www/threstore}"
SERVICE_USER="${SERVICE_USER:-threstore}"
SERVICE_NAME="threstore"
DB_DIR="/var/lib/threstore"
LOG_DIR="/var/log/threstore"
WORKERS="${WORKERS:-4}"
BIND_ADDR="127.0.0.1:8000"
REPO_URL="${REPO_URL:-https://github.com/Threstore-Studio/Threstore.git}"
DOMAIN="${DOMAIN:-}"
EMAIL="${EMAIL:-admin@${DOMAIN:-example.com}}"

log() { echo -e "\n[deploy] $*"; }

# ---------- 0. 前置检查 ----------
if [[ "${EUID}" -ne 0 ]]; then
    echo "请以 root 运行：sudo bash deploy/deploy.sh" >&2
    exit 1
fi
if ! command -v apt-get >/dev/null 2>&1; then
    echo "本脚本面向 Ubuntu/Debian，其他系统请手动执行部署文档中的步骤。" >&2
    exit 1
fi

log "1/8 安装系统依赖"
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y -qq python3 python3-venv python3-pip python3-dev build-essential \
    nginx ufw curl git openssl >/dev/null
if [[ -n "${DOMAIN}" ]]; then
    apt-get install -y -qq certbot python3-certbot-nginx >/dev/null
fi

log "2/8 创建运行账户与目录"
if ! id -u "${SERVICE_USER}" >/dev/null 2>&1; then
    useradd --system --home-dir "${APP_DIR}" --shell /usr/sbin/nologin "${SERVICE_USER}"
fi
mkdir -p "${APP_DIR}" "${DB_DIR}" "${LOG_DIR}"

log "3/8 获取代码"
if [[ ! -f "${APP_DIR}/app.py" ]]; then
    git clone "${REPO_URL}" "${APP_DIR}"
else
    log "代码已存在于 ${APP_DIR}，跳过克隆（如需更新请手动 git pull）"
fi
cd "${APP_DIR}"

log "4/8 创建虚拟环境并安装 Python 依赖"
if [[ ! -x "${APP_DIR}/venv/bin/python" ]]; then
    python3 -m venv "${APP_DIR}/venv"
fi
"${APP_DIR}/venv/bin/pip" install --quiet --upgrade pip
"${APP_DIR}/venv/bin/pip" install --quiet -r "${APP_DIR}/requirements.txt"

log "5/8 准备数据库（放到 Web 根目录之外）"
if [[ ! -f "${DB_DIR}/store.db" && -f "${APP_DIR}/store.db" ]]; then
    cp "${APP_DIR}/store.db" "${DB_DIR}/store.db"
fi
# 生成一个强随机 SECRET_KEY，写进 systemd 环境；不要复用开发默认值
SECRET_KEY="$(openssl rand -hex 32)"

log "6/8 写入 systemd 单元"
sed -e "s#User=threstore#User=${SERVICE_USER}#g" \
    -e "s#Group=threstore#Group=${SERVICE_USER}#g" \
    -e "s#/var/www/threstore#${APP_DIR}#g" \
    -e "s#/var/lib/threstore#${DB_DIR}#g" \
    -e "s#/var/log/threstore#${LOG_DIR}#g" \
    -e "s#--workers 4#--workers ${WORKERS}#g" \
    -e "s#REPLACE_WITH_RANDOM_64_HEX#${SECRET_KEY}#g" \
    "${APP_DIR}/deploy/threstore.service" > "/etc/systemd/system/${SERVICE_NAME}.service"
systemctl daemon-reload
systemctl enable --now "${SERVICE_NAME}"
sleep 2
if ! systemctl is-active --quiet "${SERVICE_NAME}"; then
    echo "服务启动失败，请查看：journalctl -u ${SERVICE_NAME} -n 50" >&2
    exit 1
fi

log "7/8 配置 Nginx 反向代理"
sed -e "s#你的域名或服务器IP#${DOMAIN:-_}#g" \
    -e "s#/var/www/threstore#${APP_DIR}#g" \
    "${APP_DIR}/deploy/threstore.conf" > "/etc/nginx/sites-available/${SERVICE_NAME}"
ln -sf "/etc/nginx/sites-available/${SERVICE_NAME}" "/etc/nginx/sites-enabled/${SERVICE_NAME}"
rm -f /etc/nginx/sites-enabled/default
nginx -t
systemctl enable --now nginx
systemctl restart nginx

log "8/8 配置防火墙（ufw；别忘了云服务商安全组也要放行）"
ufw allow OpenSSH >/dev/null 2>&1 || ufw allow 22/tcp >/dev/null 2>&1
ufw allow 80/tcp >/dev/null 2>&1
ufw allow 443/tcp >/dev/null 2>&1
ufw --force enable >/dev/null 2>&1

if [[ -n "${DOMAIN}" ]]; then
    log "额外：用 Certbot 申请免费 HTTPS 证书并自动续期"
    certbot --nginx -d "${DOMAIN}" --non-interactive --agree-tos -m "${EMAIL}" --redirect
fi

log "部署完成 ✅"
echo "----------------------------------------------------------------"
echo "服务状态： systemctl status ${SERVICE_NAME} --no-pager"
echo "应用日志： tail -f ${LOG_DIR}/error.log"
echo "内部自检： curl -I http://127.0.0.1:8000"
echo "公网访问： http://${DOMAIN:-服务器IP}  （首次打开会进入 /setup 创建管理员）"
echo "SECRET_KEY 已生成并写入 /etc/systemd/system/${SERVICE_NAME}.service，请妥善备份。"
echo "----------------------------------------------------------------"
