<div align="center">

# YQZXHUB NEXT

**一个功能完整、开箱即用的游戏商店与开发者平台** —— 仿 Steam 商店体验，融入 TapTap 式开发者后台，全站黑灰渐变设计。

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.x-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](#贡献)

</div>

---

## 📖 简介

YQZXHUB NEXT 是一个基于 **Flask + SQLite** 的游戏分发平台，包含面向玩家的**商店 / 社区 / 个人中心**，面向开发者的**开发者门户（SDK、版本管理、审核、数据分析）**，以及面向运营的**管理控制台**。项目零前端框架依赖，原生 HTML / CSS / JS 实现，部署简单，二次开发友好。

- 🎨 **统一设计语言**：全站黑灰渐变 + 白灰渐变 + 白色点缀 + 12px 圆角矩形
- 🧩 **模块清晰**：商店、社区、好友、聊天、点数商店、开发者门户、管理后台七大模块
- 🔐 **安全可靠**：CSRF 防护、管理员审核、权限分层、首次启动引导创建管理员
- 📦 **开箱即用**：仅依赖 Python 标准库 + Flask，SQLite 单文件数据库

---

## ✨ 核心特性

### 玩家侧
| 功能 | 说明 |
|---|---|
| 🛒 游戏商店 | 分类浏览、搜索、标签筛选、**付费购买/免费领取**、购物车、结算、个人游戏库 |
| 💳 商业化钱包 | **人民币余额购买游戏**、微信/支付宝充值、资金流水、订单号与明细、购买历史、CDKEY 兑换 |
| 🔐 支付网关 | 微信 Native 扫码 / 支付宝当面付，管理员配置商户号与密钥；内置测试模式可零成本演示到账 |
| 🔥 发现 | 热销榜 TOP10、限时促销倒计时、好友在玩动态、个性化推荐 |
| 💬 社区系统 | 话题、帖子、游戏评测（支持赞同/反对）、开发者回复 |
| 👥 社交 | 好友申请、私聊、群聊、在线状态 |
| 💎 点数商店 | 签到领点、按游戏/系列分类横向滑动卡片兑换头像、主页背景、表情、头像框、全站背景；推荐位由管理员指定 |
| 🎭 个性化 | 装备头像框、个人主页背景，实时生效 |
| 📈 等级经验 | 登录/评论/社区发文/被下载赚经验，200 经验升 1 级，个人主页展示等级进度与荣誉墙 |
| 🏆 详情页 | 成就墙（解锁进度）、评测统计图表、DLC/追加内容、预告片与截图画廊 |
| 🖥️ 客户端 | Electron 客户端 API、云存档（版本历史与回滚）、灰度更新、成就解锁 |
| 🎨 MONO 视觉 | 黑白画廊设计语言：点阵纹理、强对比实心白按钮、编辑感编号标题，区别于 Steam/WeGame/TapTap |

### 开发者侧
| 功能 | 说明 |
|---|---|
| 📊 数据看板 | 下载/销售趋势、评测概览 |
| 📦 版本管理 | 版本上传、渠道管理、灰度发布比例、更新说明、安装包配置 |
| 🖼️ 商店素材 | 图标、Logo、主视觉图、实机截图、宣传视频上传（选择即上传 + 进度条 + 自动保存） |
| 🧩 SDK 设置 | 存档方式（本地/云/双写）、存档路径、安装方式配置 |
| 👥 团队管理 | 邀请已认证开发者组建团队，把应用共享给团队成员共同管理 |
| 🏆 成就管理 | 为应用配置成就，玩家经 yqzxhubwork API 解锁并获得点数/经验 |
| 💰 财务中心 | 作品销售分成（默认 70%）、可提现余额、提现申请与审核记录 |
| 🏷️ 点数物品 | 提交装饰物品，管理员审核后上架 |

### 管理侧
- 用户管理、游戏审核、开发者认证、点数商店审核、站内通知、评测管理、工单处理
- **站点设置**：首页板块显隐与排序、全站视觉样式、9 项功能权限开关、积分经验规则、点数商店推荐、**支付网关与分成比例**
- **充值订单管理**：查看全部钱包充值记录与到账状态
- **提现审核**：审核开发者提现申请（通过/驳回/打款），打款时自动扣除余额
- 积分经济：登录 +100 / 发评论 +50 / 社区发文 +200 / 游戏被下载给开发者 +400；签到 +50、连签 +100；评论与社区每日经验上限 200（**点数仅用于装饰兑换，不用于买游戏**）

---

## 📸 界面预览

> 截图位于 `docs/screenshots/`，均为实际运行界面。

<div align="center">

| 商店首页 | 开发者门户 |
|:---:|:---:|
| ![商店首页](docs/screenshots/store-home.png) | ![开发者门户](docs/screenshots/developer-dashboard.png) |

| 版本管理 | 点数商店 |
|:---:|:---:|
| ![版本管理](docs/screenshots/version-management.png) | ![点数商店](docs/screenshots/points-shop.png) |

| 管理控制台 | 图片上传 |
|:---:|:---:|
| ![管理控制台](docs/screenshots/admin-console.png) | ![图片上传](docs/screenshots/media-upload.png) |

| 站点设置 | 成就管理 |
|:---:|:---:|
| ![站点设置](docs/screenshots/site-settings.png) | ![成就管理](docs/screenshots/achievements.png) |

| 游戏详情 | CDKEY 兑换 |
|:---:|:---:|
| ![游戏详情](docs/screenshots/game-detail.png) | ![CDKEY 兑换](docs/screenshots/redeem.png) |

| 商业化钱包 | 充值 |
|:---:|:---:|
| ![钱包](docs/screenshots/wallet.png) | ![充值](docs/screenshots/recharge.png) |

| 支付设置 | 开发者财务 |
|:---:|:---:|
| ![支付设置](docs/screenshots/payment-settings.png) | ![财务](docs/screenshots/finance.png) |

</div>

---

## 🚀 快速开始

### 1. 环境要求

- Python 3.8+（推荐 3.11）
- 无需 Redis / 消息队列等外部服务

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

> 说明：`requirements.txt` 已锁定到验证通过的版本（Flask 3.1.3 / Werkzeug 3.1.9 / Pillow 12.3.0 / gunicorn 23.0.0），并已在 Python 3.11 环境验证。

> **生产部署**：不要用 `flask run` 直接对外服务。完整的三层架构（Gunicorn + systemd + Nginx + HTTPS + 防火墙）见 **[DEPLOY.md](DEPLOY.md)**，一键脚本为 `deploy/deploy.sh`。

### 3. 首次初始化

```bash
python app.py
```

浏览器访问 **http://127.0.0.1:5000**。首次启动会进入 `/setup` 初始化引导页，创建第一个管理员账户（系统默认没有管理员，也没有任何演示数据）。

```
初始化流程：访问首页 → 自动跳转 /setup → 填写管理员账户名/昵称/密码 → 完成 → 进入商店
```

> 初始化完成后 `/setup` 自动关闭。若要重新初始化，删除 `store.db` 后重启即可。

### 4. 可选：设置初始化口令

如需限制谁能初始化，可在启动前设置环境变量 `SETUP_INVITE`，初始化页会要求输入该口令：

```bash
SETUP_INVITE=your-secret python app.py
```

### 5. 配置密钥

生产环境请务必设置 `SECRET_KEY`：

```bash
export SECRET_KEY="your-random-secret-key"
```

---

## 📁 目录结构

```
YQZX-web/
├── app.py                      # 主程序：路由、业务逻辑、客户端 API（含完整中文注释）
├── db.py                       # 数据层：建表、连接管理、旧库字段迁移
├── data.py                     # 初始化策略说明（不预置任何演示数据）
├── art.py                      # 自动美术渲染工具（当前已停用）
├── store.db                    # SQLite 数据库（首次运行自动创建）
├── requirements.txt            # Python 依赖
├── templates/                  # Jinja2 模板
│   ├── base.html               # 玩家站基础布局
│   ├── partner_base.html       # 开发者门户基础布局
│   ├── admin_base.html         # 管理控制台基础布局
│   ├── partner/                # 开发者门户页面
│   └── admin/                  # 管理控制台页面
├── static/
│   ├── css/                    # store / partner / admin 三套样式
│   ├── js/                     # 前端脚本
│   └── images/                 # 图片资源（含 examples 示例图）
├── uploads/                    # 运行时上传目录（builds / media / avatars / apps）
└── docs/screenshots/           # README 配图
```

---

## 🧩 功能模块

### 客户端 API (`/api/yqzxhubwork/v1/*`)

供 Electron 客户端调用的 REST API，同时保留旧路径 `/api/yqzxwork/v1/*` 兼容：

| 端点 | 说明 |
|---|---|
| `/auth` | 登录认证 |
| `/install` | 查询可安装游戏 |
| `/build` | 版本包查询与下载 |
| `/cloud` | 云存档上传/下载/删除（带版本历史与 MD5 ETag） |
| `/cloud/<name>/versions` | 云存档历史版本列表 |
| `/cloud/<name>/restore` | 回滚到指定历史版本 |
| `/achievements` | 成就列表与解锁状态 |
| `/achievements/<code>/unlock` | 解锁成就并发放奖励（幂等） |

另有 `/api/client/v1/*` 系列接口支撑客户端登录、注册、状态同步。这些 API 可由管理员在「站点设置 → 权限开关」中一键关闭。

### 灰度发布

开发者可为每个版本设置 1–100% 的灰度比例，系统按用户 ID 哈希稳定分流，保证同一用户始终获得相同版本。

### 商业化钱包与点数（双货币体系）

- **人民币钱包**：用于购买游戏与追加内容。开发者在「定价」页设置**元**为单位的售价与折扣；玩家用钱包余额结算，生成订单与明细、作品入库。预置 CDKEY 激活码可在兑换页直接入库。
- **充值渠道**：管理员在「站点设置 → 支付网关与分成」填入微信/支付宝商户号与密钥即可启用真实收款（微信 Native 扫码 / 支付宝当面付，异步回调验签后自动到账）；未配置商户时可用内置的**测试模式**零成本演示完整支付到账流程。
- **开发者分成**：每笔订单按可配置比例（默认 70%）计入开发者钱包，开发者在「财务」页申请提现，管理员审核打款后自动扣除余额。全部资金变动都有流水记录。
- **点数**（与钱包完全独立，仅用于装饰）：奖励规则管理员可配置——每日首次登录 +100、发评论 +50、社区发文 +200、应用被下载给开发者 +400
- 签到 +50 点 +50 经验，连续签到额外 +100 点 +100 经验
- 经验每 200 升 1 级；评论与社区发文每日经验上限 200，防止刷分
- 点数商店物品由开发者提交、管理员审核，或管理员直接添加；推荐位由管理员指定
- 物品按**游戏 / 系列**分类，而非按类型堆叠
- 兑换后装备即时生效（头像、头像框、主页背景、表情、全站背景）

---

## ⚙️ 配置说明

配置集中在 `app.py` 顶部的 `app.config`：

| 配置项 | 环境变量 | 默认值 | 说明 |
|---|---|---|---|
| `SECRET_KEY` | `SECRET_KEY` | `dev-change-me-yqzx` | 会话签名密钥，生产必须修改 |
| `DATABASE` | `DATABASE` | `store.db` | SQLite 数据库路径；生产建议设为 Web 根目录之外的绝对路径 |
| `SETUP_INVITE` | `SETUP_INVITE` | 空 | 初始化口令，设置后 `/setup` 需输入 |

支付网关密钥、开发者分成比例等管理项在站点管理后台配置，不写入代码或环境变量。生产部署所需的全部环境变量见 [DEPLOY.md](DEPLOY.md)。

上传限制：
- 版本包单个文件上限 **2GB**
- 头像 **4MB**；商店图片/视频按页面标注的规格限制

---

## 🛠️ 技术栈

| 层次 | 技术 | 版本 / 说明 |
|---|---|---|
| 运行时 | Python | 3.11（3.8+ 可运行） |
| Web 框架 | Flask + Werkzeug + Jinja2 | 3.1.3 / 3.1.9 / 3.1.6 |
| 数据库 | SQLite 3 | 53 张表；启动时自动增量迁移（`ALTER TABLE` / `CREATE TABLE IF NOT EXISTS`） |
| 前端 | 原生 HTML5 / CSS3 / JavaScript | 无构建步骤，XMLHttpRequest 分片上传与进度条 |
| 视觉 | MONO 黑白灰画廊风格 | 圆角卡片、点阵纹理、程序化 SVG 占位图 |
| 图像处理 | Pillow | 12.3.0，头像裁剪与图片合法性校验 |
| 支付 | 微信支付 v2 Native / 支付宝当面付 | 见 `payment.py`；支持免密钥测试模式 |
| 生产部署 | Gunicorn + systemd + Nginx | Gunicorn 23.0.0；详见 [DEPLOY.md](DEPLOY.md) |
| 安全 | ufw + Certbot | 防火墙双层放行与免费 HTTPS 证书 |
| 客户端 | Electron（外部项目） | 通过 REST API 对接 `/api/yqzxhubwork/v1/*` |

版本锁定见 [requirements.txt](requirements.txt)。

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建特性分支：`git checkout -b feature/your-feature`
3. 提交更改：`git commit -m "feat: 添加某功能"`
4. 推送分支：`git push origin feature/your-feature`
5. 提交 Pull Request

请确保新增代码配有清晰的中文注释，并保持全站黑灰渐变的设计风格。

---

## 📄 版权与许可

### 本项目

本项目源代码采用 [MIT License](LICENSE) 开源，版权所有 © 2026 YQZXHUB。你可以自由使用、复制、修改、合并、发布、分发、再许可或销售本软件副本，条件是保留版权声明与许可文本。软件按“原样”提供，不作任何明示或暗示的担保。

### 第三方组件

项目依赖的开源组件分别遵循各自的许可证，著作权归原作者所有，本项目仅通过包管理器引用，未修改其源码：

| 组件 | 用途 | 许可 |
|---|---|---|
| Flask / Werkzeug / Jinja2 | Web 框架与模板引擎 | BSD-3-Clause |
| requests | 支付网关 HTTP 回调 | Apache-2.0 |
| Pillow | 图像处理 | HPND |
| Gunicorn | 生产 WSGI 服务器 | MIT |
| Nginx / Certbot / ufw | 生产反向代理、证书与防火墙 | BSD-2-Clause / Apache-2.0 / GPL-2.0 |

完整依赖及锁定版本见 [requirements.txt](requirements.txt)。网站内的"关于"页面（`/about`）也提供同样的版权说明。

### 商标与素材声明

- Steam 是 Valve Corporation 的商标，TapTap 是心动公司的商标，WeGame 是腾讯公司的商标。本项目与上述公司无任何关联，界面布局仅作参考，不包含其源代码、商标图形或专有素材。
- 微信支付是腾讯公司的商标，支付宝是蚂蚁集团的商标。接入真实支付前，请自行向对应平台申请商户资质，并遵守其服务协议与结算规则。
- 平台内作品、图片、文字、评测等内容均由用户上传，上传者应确保其合法性；本项目不对用户内容的合法性承担责任。

### 支付与合规

`payment.py` 中的支付网关仅提供接口对接能力，默认以测试模式运行，不代收、不沉淀任何真实资金。生产环境的商户号、密钥、回调地址由站点管理员在管理后台自行配置，请依当地法规完成经营主体登记与税务处理。

---

<div align="center">

**YQZXHUB NEXT** — 让每一个游戏都能被看见 ⭐

如果这个项目对你有帮助，欢迎 Star 支持！

</div>
