# Threstore

[English](README.md) | **简体中文**

<p align="center">
  <a href="https://github.com/Threstore-Studio/Threstore">
    <img src="docs/brand/logo-horizontal.png" alt="Threstore" width="760">
  </a>
</p>

一个基于 Flask 的开源游戏分发平台，提供玩家商店、开发者门户和管理控制台，采用人民币钱包结算并保留独立的点数成长体系。

<p>
  <a href="https://github.com/Threstore-Studio/Threstore/stargazers">
    <img src="https://img.shields.io/github/stars/Threstore-Studio/Threstore?style=for-the-badge&logo=github&label=stars" alt="Stars">
  </a>
  <a href="https://github.com/Threstore-Studio/Threstore/network/members">
    <img src="https://img.shields.io/github/forks/Threstore-Studio/Threstore?style=for-the-badge&logo=github&label=forks" alt="Forks">
  </a>
  <a href="https://github.com/Threstore-Studio/Threstore/issues">
    <img src="https://img.shields.io/github/issues/Threstore-Studio/Threstore?style=for-the-badge&logo=github&label=issues" alt="Issues">
  </a>
  <img src="https://img.shields.io/github/license/Threstore-Studio/Threstore?style=for-the-badge&label=license" alt="License">
  <img src="https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Flask-3.1.3-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask">
</p>

<table>
  <tr>
    <td width="50%" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/pin/?username=Threstore-Studio&repo=Threstore&theme=github_dark&show_owner=true">
        <img src="https://github-readme-stats.vercel.app/api/pin/?username=Threstore-Studio&repo=Threstore&show_owner=true" alt="Threstore 项目卡片">
      </picture>
    </td>
    <td width="50%" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=Threstore-Studio&layout=compact&theme=github_dark">
        <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Threstore-Studio&layout=compact" alt="主要语言">
      </picture>
    </td>
  </tr>
</table>

## 目录

- [项目简介](#项目简介)
- [功能特性](#功能特性)
- [快速开始](#快速开始)
- [生产部署](#生产部署)
- [文档](#文档)
- [目录结构](#目录结构)
- [配置](#配置)
- [技术栈](#技术栈)
- [版权与许可](#版权与许可)
- [贡献](#贡献)
- [星标趋势](#星标趋势)

## 项目简介

Threstore 是一个可自托管的游戏分发平台，涵盖面向玩家的商店、社区与个人中心，面向开发者的作品托管门户，以及面向运营的管理后台。后端使用 Python 与 Flask，数据库采用 SQLite，前端为原生 HTML、CSS 与 JavaScript，无构建步骤，部署和二次开发成本较低。

平台采用双货币体系：人民币钱包用于游戏购买与开发者分成结算，点数仅用于签到奖励与装饰物品兑换，两者相互独立。支付网关支持微信支付 Native 扫码与支付宝当面付，并内置测试模式，便于在未配置商户资质时演示完整交易流程。

界面采用 MONO 黑白灰设计语言，与主流商店形成区分。

## 功能特性

**玩家端**

- 商店浏览、搜索与标签筛选，支持付费购买、免费领取、购物车与订单
- 人民币钱包充值、资金流水、购买历史与 CDKEY 兑换
- 微信支付与支付宝支付网关，支持回调验签与测试模式
- 游戏库、愿望单、评测、社区话题、好友与私信
- 签到、等级经验、成就荣誉墙与个性化装饰
- Electron 客户端 API、云存档版本历史与灰度更新

**开发者端**

- 作品审核、版本管理与灰度发布、商店素材上传
- SDK 与存档方式配置、成就管理
- 团队管理：邀请已认证开发者共享应用
- 财务中心：销售分成、提现申请与审核记录

**管理端**

- 用户、作品、开发者、商店物品与评测审核
- 站点布局、视觉样式与功能权限开关
- 支付网关配置、分成比例、充值订单与提现审核
- 积分经验规则与点数商店推荐位管理

## 快速开始

环境要求：Python 3.8 及以上（推荐 3.11），无需 Redis 或消息队列。

```bash
git clone https://github.com/Threstore-Studio/Threstore.git
cd Threstore
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

浏览器访问 `http://127.0.0.1:5000`。首次启动会自动跳转到 `/setup`，创建第一个管理员账户。系统默认不含管理员账户与演示数据。初始化完成后 `/setup` 自动关闭。

如需限制初始化权限，可在启动前设置 `SETUP_INVITE` 环境变量；生产环境必须设置 `SECRET_KEY`。

## 生产部署

生产环境不应直接使用 `flask run` 或 `python app.py` 对外服务。项目提供完整的三层架构方案：Gunicorn 运行 Flask，Nginx 处理公网请求与静态资源，systemd 保证进程异常后自动恢复。

一键部署：

```bash
sudo DOMAIN=game.example.com EMAIL=admin@example.com bash deploy/deploy.sh
```

完整的分步说明、防火墙配置、数据库隔离、HTTPS 证书与验收清单见 [DEPLOY.md](DEPLOY.md)。

## 文档

| 文档 | 说明 |
|---|---|
| [DEPLOY.md](DEPLOY.md) | 生产部署、安全配置与运维手册 |
| [NOTES.md](NOTES.md) | 功能变更与实现说明 |
| [LICENSE](LICENSE) | MIT 许可证全文 |
| [requirements.txt](requirements.txt) | 依赖及锁定版本 |

客户端 REST API 端点说明见下文目录结构后的 API 章节，或查阅 `app.py` 中 `/api/threstore/v1/*` 路由。

## 目录结构

```
Threstore/
├── app.py                  # 主程序：路由、业务逻辑与客户端 API
├── db.py                   # 数据层：建表、连接管理与旧库迁移
├── payment.py              # 支付网关：微信支付与支付宝
├── data.py                 # 初始化策略说明
├── art.py                  # 美术渲染工具（当前停用）
├── requirements.txt        # Python 依赖
├── templates/              # Jinja2 模板（玩家站、开发者门户、管理后台）
├── static/                 # 样式、脚本与图片资源
├── uploads/                # 运行时上传目录（版本包、媒体、头像、应用数据）
├── deploy/                 # 生产部署配置与一键脚本
├── docs/screenshots/       # 界面截图
└── store.db                # SQLite 数据库（首次运行自动创建）
```

## 配置

配置集中在 `app.py` 顶部的 `app.config`：

| 配置项 | 环境变量 | 默认值 | 说明 |
|---|---|---|---|
| `SECRET_KEY` | `SECRET_KEY` | `dev-change-me-yqzx` | 会话签名密钥，生产环境必须修改 |
| `DATABASE` | `DATABASE` | `store.db` | 数据库路径，生产环境建议设为 Web 根目录之外的绝对路径 |
| `SETUP_INVITE` | `SETUP_INVITE` | 空 | 初始化口令，设置后 `/setup` 需输入 |

支付网关密钥、开发者分成比例等管理项在管理后台配置，不写入代码或环境变量。上传限制：版本包单文件上限 2GB，头像 4MB。

## 技术栈

| 层次 | 技术 | 版本或说明 |
|---|---|---|
| 运行时 | Python | 3.11（3.8+ 可运行） |
| Web 框架 | Flask、Werkzeug、Jinja2 | 3.1.3 / 3.1.9 / 3.1.6 |
| 数据库 | SQLite 3 | 启动时自动增量迁移 |
| 前端 | HTML5、CSS3、JavaScript | 无构建步骤，XMLHttpRequest 上传 |
| 图像处理 | Pillow | 12.3.0 |
| 支付 | 微信支付 Native、支付宝当面付 | 支持测试模式 |
| 生产部署 | Gunicorn、systemd、Nginx | 见 DEPLOY.md |
| 安全 | ufw、Certbot | 防火墙与 HTTPS 证书 |
| 客户端 | Electron（外部项目） | 通过 REST API 对接 |

## 版权与许可

### 本项目

源代码采用 [MIT License](LICENSE) 开源，版权所有 2026 Threstore。允许自由使用、复制、修改、合并、发布、分发、再许可或销售软件副本，条件是保留版权声明与许可文本。软件按“原样”提供，不作任何明示或暗示的担保。

### 第三方组件

项目依赖的开源组件分别遵循各自的许可证，著作权归原作者所有，本项目仅通过包管理器引用，未修改其源码：

| 组件 | 用途 | 许可 |
|---|---|---|
| Flask / Werkzeug / Jinja2 | Web 框架与模板引擎 | BSD-3-Clause |
| requests | 支付网关 HTTP 回调 | Apache-2.0 |
| Pillow | 图像处理 | HPND |
| Gunicorn | 生产 WSGI 服务器 | MIT |
| Nginx / Certbot / ufw | 反向代理、证书与防火墙 | BSD-2-Clause / Apache-2.0 / GPL-2.0 |

### 商标与素材声明

Steam 是 Valve Corporation 的商标，TapTap 是心动公司的商标，WeGame 是腾讯公司的商标。本项目与上述公司无关联，界面布局仅作参考，不包含其源代码、商标图形或专有素材。微信支付是腾讯公司的商标，支付宝是蚂蚁集团的商标。接入真实支付前请自行向对应平台申请商户资质并遵守其协议。

平台内作品、图片、文字与评测等内容均由用户上传，上传者应确保其合法性，本项目不对用户内容的合法性承担责任。

### 支付与合规

`payment.py` 中的支付网关仅提供接口对接能力，默认以测试模式运行，不代收或沉淀任何真实资金。生产环境的商户号、密钥与回调地址由站点管理员在管理后台自行配置，请依当地法规完成经营主体登记与税务处理。

网站内的关于页面（`/about`）提供同样的版权说明。

## 贡献

欢迎提交 Issue 和 Pull Request。

1. Fork 本仓库
2. 创建特性分支：`git checkout -b feature/your-feature`
3. 提交更改：`git commit -m "feat: 添加某功能"`
4. 推送分支：`git push origin feature/your-feature`
5. 提交 Pull Request

请确保新增代码配有清晰的中文注释，并保持全站黑灰渐变的设计风格。

## 星标趋势

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=Threstore-Studio/Threstore&type=Date&theme=dark">
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=Threstore-Studio/Threstore&type=Date&theme=light">
  <img src="https://api.star-history.com/svg?repos=Threstore-Studio/Threstore&type=Date" alt="Star History Chart">
</picture>
