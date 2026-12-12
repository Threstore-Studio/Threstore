# Threstore 生产部署指南

把开发期的 `flask run` 换成生产级「三层架构」：

```
公网用户 ──> Nginx (:80/:443) ──> Gunicorn (127.0.0.1:8000) ──> Flask (app:app)
                  │                        │
              静态文件直出            systemd 守护 / 自动拉起
```

- **Nginx**：挡在最前面，处理公网流量、静态文件、大文件上传、HTTPS。
- **Gunicorn**：真正的 WSGI 服务器，多工作进程跑 Flask。
- **systemd**：进程崩溃或服务器重启后自动拉起服务。

---

## 一键部署（推荐）

在**全新的 Ubuntu 22.04/24.04 服务器**上：

```bash
# 域名部署（自动申请 HTTPS 证书）
sudo DOMAIN=game.example.com EMAIL=admin@example.com bash deploy/deploy.sh

# 先用 IP 试跑（不配 HTTPS）
sudo bash deploy/deploy.sh
```

脚本会自动完成：装依赖 → 建专用账户 → 建虚拟环境 → 生成随机 `SECRET_KEY` → 数据库移出 Web 根目录 → 写 systemd 单元并设开机自启 → 配 Nginx 反代 → 配 ufw 防火墙 → （有域名时）Certbot HTTPS。

部署完打开 `http://你的域名/`，首次会进入 `/setup` 创建管理员。

---

## 手动分步（理解每一步在做什么）

### 第一步：安装并试跑 Gunicorn

```bash
cd /var/www/threstore
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt      # 已含 gunicorn==23.0.0

# 绑定 127.0.0.1，绝不绑 0.0.0.0（避免绕过 Nginx 直接暴露）
gunicorn -w 4 -b 127.0.0.1:8000 app:app
```

`-w 4` 是工作进程数，官方建议初始值 = CPU 核数 × 2（用 `nproc` 查核数）。本平台有 2GB 版本包上传，所以生产单元里另加了 `--timeout 300`。

另开一个终端验证：

```bash
curl -I http://127.0.0.1:8000/          # 应返回 302 -> /setup（新库）
curl -I http://127.0.0.1:8000/static/css/mono-ui.css   # 应返回 200
```

### 第二步：systemd 托管 Gunicorn

单元文件已备好：`deploy/threstore.service`。关键项：

| 配置项 | 作用 |
|---|---|
| `User=threstore` | 专用低权限账户，不用 root |
| `WorkingDirectory=/var/www/threstore` | 应用根目录 |
| `Environment="PATH=.../venv/bin"` | 指向虚拟环境 |
| `Environment="SECRET_KEY=..."` | 强随机密钥（部署脚本自动生成） |
| `Environment="DATABASE=/var/lib/threstore/store.db"` | 数据库在 Web 根目录之外 |
| `ExecStart=... gunicorn -w 4 -b 127.0.0.1:8000 app:app` | 启动命令 |
| `Restart=always` | **核心**：崩溃/重启后自动拉起 |

```bash
sudo cp deploy/threstore.service /etc/systemd/system/threstore.service
# 先把文件里的 SECRET_KEY 占位符换成随机值：
sudo sed -i "s#REPLACE_WITH_RANDOM_64_HEX#$(openssl rand -hex 32)#g" /etc/systemd/system/threstore.service
sudo systemctl daemon-reload
sudo systemctl enable --now threstore
systemctl status threstore --no-pager
journalctl -u threstore -n 50            # 排错看日志
```

### 第三步：Nginx 反向代理

配置见 `deploy/threstore.conf`：

- `/` → `proxy_pass http://127.0.0.1:8000`（带标准转发头）。
- `/static/` → `alias` 直出，缓存 30 天。
- `client_max_body_size 2048M`：应用允许 2GB 上传，Nginx 默认 1M 会报 413。
- 拦截 `.db/.sqlite/.sql/.env` 直链（深度防御）。

```bash
sudo cp deploy/threstore.conf /etc/nginx/sites-available/threstore
sudo ln -s /etc/nginx/sites-available/threstore /etc/nginx/sites-enabled/threstore
sudo rm -f /etc/nginx/sites-enabled/default
sudo nginx -t                          # 语法检查
sudo systemctl reload nginx
curl -I http://服务器IP/               # 走 Nginx 访问
```

---

## 交易类平台的三项必做事项

### 1. 防火墙：两套都要放行

云服务商的**安全组**和服务器内部的 **ufw** 是独立的两层，必须**两边都放行** 80/443，否则外网死活打不开。

```bash
# 服务器内部
sudo ufw allow OpenSSH                 # 先放行 SSH，避免把自己锁在外面
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable
sudo ufw status verbose
```

云平台控制台：安全组入站规则添加 `TCP 80`、`TCP 443`（来源是 `0.0.0.0/0` 和 `::/0`）。SSH 的 22 端口建议只放行你的办公 IP。

### 2. 数据库：别用 SQLite 扛生产并发

**当前已做的安全措施**（本部署脚本已落实）：
- 数据库放在 `/var/lib/threstore/store.db`，**不在 Web 根目录内**，Nginx 也不会提供它。
- Nginx 显式拒绝 `.db/.sqlite/.sql/.env` 后缀的直接访问。
- SQLite 单文件、写锁粒度粗，交易+签到+分成同时写时可能出现 `database is locked`。

**生产建议换成 PostgreSQL（内网，不暴露公网）**：

代码层面这是一个独立的迁移任务，不能只改配置——本项目的数据层是原生 `sqlite3`，涉及：
- `sqlite3.connect` / `sqlite3.Row` / `PRAGMA table_info`
- DDL 默认值 `datetime('now','localtime')`、`AUTOINCREMENT`
- SQL 函数 `date('now','localtime')`、`substr()`、`INSERT OR IGNORE`
- 占位符 `?`（psycopg2 用 `%s`）

迁移路径（建议作为独立任务执行并回归测试）：
1. 内网起 PostgreSQL：`sudo apt install postgresql`，只监听 `127.0.0.1`，设强密码。
2. 装驱动：`pip install psycopg2-binary`。
3. 在 `db.py` 增加 `get_db()` 的 PostgreSQL 分支，或引入 SQL 兼容层统一翻译上述语法。
4. 用迁移脚本把 `store.db` 的表结构与数据导入 PostgreSQL。
5. 全量回归：注册登录、签到、购买扣款、开发者分成、提现审核。
6. 迁移完成后在 systemd 里改用 `DATABASE_URL` 连接，防火墙禁止 5432 对公网开放。

> 需要我直接把这一步做掉吗？它涉及数据层改造和完整回归测试，适合作为一次独立交付。

### 3. HTTPS：交易类平台没有证书用户不敢下单

有域名时，部署脚本已自动执行 Certbot；手动执行：

```bash
sudo certbot --nginx -d game.example.com -m admin@example.com --agree-tos --redirect
sudo certbot renew --dry-run             # 验证自动续期（systemd timer 已自带）
```

手动 SSL 配置参考 `deploy/threstore-ssl.conf`，含 HSTS、X-Frame-Options 等安全响应头。

---

## 验收清单

| 检查项 | 命令 / 预期 |
|---|---|
| Gunicorn 在跑 | `systemctl is-active threstore` → `active` |
| 只绑本地端口 | `ss -ltnp \| grep 8000` → `127.0.0.1:8000` |
| 崩溃自动拉起 | `sudo kill -9 <gunicorn master pid>`，几秒后 `systemctl status` 应恢复 active |
| 反代生效 | `curl -I http://服务器IP/` → 200/302，响应头 `Server: nginx` |
| 静态直出 | `curl -I http://服务器IP/static/css/mono-ui.css` → 带 `Cache-Control: max-age=2592000` |
| 大文件上传 | Nginx `client_max_body_size 2048M`，Gunicorn `--timeout 300` |
| 数据库不可下载 | `curl http://服务器IP/store.db` → 404 |
| HTTPS | 浏览器锁形图标；`certbot renew --dry-run` 通过 |
| 重启存活 | `sudo reboot` 后服务与 Nginx 自动恢复 |

## 常用运维命令

```bash
systemctl status threstore              # 看状态
systemctl restart threstore             # 改完代码后重启（gunicorn 不热重载）
journalctl -u threstore -f              # 实时日志
tail -f /var/log/threstore/error.log    # Gunicorn 错误日志
tail -f /var/log/nginx/access.log     # 访问日志
nginx -t && systemctl reload nginx    # 改 Nginx 配置后
```

## 更新代码

```bash
cd /var/www/threstore
git pull
source venv/bin/activate && pip install -r requirements.txt
sudo systemctl restart threstore
```
