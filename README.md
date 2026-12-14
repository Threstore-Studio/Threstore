# Threstore

**English** | [简体中文](README.zh-CN.md)

<p align="center">
  <a href="https://github.com/Threstore-Studio/Threstore">
    <img src="docs/brand/logo-horizontal.png" alt="Threstore" width="760">
  </a>
</p>

An open-source, self-hostable game distribution platform built with Flask. It ships a player-facing store, a developer portal, and an admin console, settling purchases through a CNY wallet while keeping an independent points progression system.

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
        <img src="https://github-readme-stats.vercel.app/api/pin/?username=Threstore-Studio&repo=Threstore&show_owner=true" alt="Threstore repository card">
      </picture>
    </td>
    <td width="50%" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=Threstore-Studio&layout=compact&theme=github_dark">
        <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Threstore-Studio&layout=compact" alt="Top languages">
      </picture>
    </td>
  </tr>
</table>

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Quick Start](#quick-start)
- [Production Deployment](#production-deployment)
- [Documentation](#documentation)
- [Desktop Client](#desktop-client)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Tech Stack](#tech-stack)
- [License](#license)
- [Contributing](#contributing)
- [Star History](#star-history)

## Overview

Threstore is a self-hostable game distribution platform covering a player-facing store, community and profile center, a developer portal for hosting titles, and an operations admin console. The backend is built with Python and Flask on SQLite; the frontend uses native HTML, CSS and JavaScript with no build step, keeping deployment and secondary development costs low.

The platform uses a dual-currency model. A CNY wallet handles game purchases and developer revenue settlement, while points are used only for check-in rewards and cosmetic items. The two are kept strictly independent. Payment gateways support WeChat Pay Native QR and Alipay Face-to-Face, with a built-in test mode so the full transaction flow can be demonstrated before merchant credentials are configured.

The interface follows a MONO black/white/gray design language, setting it apart from mainstream stores.

## Features

**Player-facing**

- Store browsing, search and tag filtering, with paid purchases, free claims, cart and orders
- CNY wallet top-up, transaction history, purchase history and CDKEY redemption
- WeChat Pay and Alipay gateways with callback signature verification and test mode
- Game library, wishlist, reviews, community topics, friends and direct messages
- Check-in, level/EXP progression, achievement wall and cosmetic customization
- Electron client API, cloud save version history and staged rollouts

**Developer-facing**

- Title review, build management, staged releases and store asset uploads
- SDK and save-path configuration, achievement management
- Team management: invite verified developers to share apps
- Finance center: revenue share, payout requests and review records

**Admin-facing**

- Review users, titles, developers, store items and reviews
- Site layout, visual styling and feature permission toggles
- Payment gateway configuration, revenue split, top-up orders and payout review
- Points/EXP rules and featured-slot management for the points shop

## Quick Start

Requirements: Python 3.8 or newer (3.11 recommended). No Redis or message queue is required.

```bash
git clone https://github.com/Threstore-Studio/Threstore.git
cd Threstore
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in a browser. On first launch it redirects to `/setup` to create the first admin account. The system ships with no admin account and no demo data. After initialization, `/setup` closes automatically.

To restrict initialization, set the `SETUP_INVITE` environment variable before launch. In production, `SECRET_KEY` must always be set.

## Production Deployment

Do not expose `flask run` or `python app.py` directly in production. The project provides a complete three-tier setup: Gunicorn runs the Flask app, Nginx handles public traffic and static assets, and systemd keeps the process alive and restarts it on failure.

One-command deployment:

```bash
sudo DOMAIN=game.example.com EMAIL=admin@example.com bash deploy/deploy.sh
```

See [DEPLOY.md](DEPLOY.md) for the full step-by-step guide, firewall configuration, database isolation, HTTPS certificates and acceptance checklist.

## Documentation

| Document | Description |
|---|---|
| [DEPLOY.md](DEPLOY.md) | Production deployment, security and operations manual |
| [NOTES.md](NOTES.md) | Feature changes and implementation notes |
| [LICENSE](LICENSE) | Full MIT license text |
| [requirements.txt](requirements.txt) | Dependencies and pinned versions |

Client REST API endpoints are documented in `app.py` under the `/api/threstore/v1/*` routes. Legacy prefixes `/api/yqzxhubwork/v1/*` and `/api/yqzxwork/v1/*` remain available for backward compatibility.

## Desktop Client

The Windows / macOS / Linux client lives in a separate repository: **[Threstore-App](https://github.com/Threstore-Studio/Threstore-App)**.

It implements a Steam-style install pipeline — chunked concurrent `Range` requests, resumable transfers, global bandwidth throttling, queue scheduling, SHA-256 verification and archive extraction — together with store browsing, library management, friends and chat, cloud saves and achievements.

## Project Structure

```
Threstore/
├── app.py                  # Main app: routes, business logic and client API
├── db.py                   # Data layer: schema, connections and migrations
├── payment.py              # Payment gateways: WeChat Pay and Alipay
├── data.py                 # Initialization strategy notes
├── art.py                  # Art rendering utilities (currently disabled)
├── requirements.txt        # Python dependencies
├── templates/              # Jinja2 templates (store, developer portal, admin)
├── static/                 # Styles, scripts and images
├── uploads/                # Runtime uploads (builds, media, avatars, app data)
├── deploy/                 # Production deployment configs and scripts
├── docs/screenshots/       # UI screenshots
└── store.db                # SQLite database (created on first run)
```

## Configuration

Configuration lives in `app.config` at the top of `app.py`:

| Key | Env var | Default | Description |
|---|---|---|---|
| `SECRET_KEY` | `SECRET_KEY` | `dev-change-me-yqzx` | Session signing key; must be changed in production |
| `DATABASE` | `DATABASE` | `store.db` | Database path; use an absolute path outside the web root in production |
| `SETUP_INVITE` | `SETUP_INVITE` | empty | Initialization passphrase; `/setup` requires it when set |

Payment gateway keys, developer revenue share and similar settings are configured in the admin console, not in code or environment variables. Upload limits: 2 GB per build file, 4 MB per avatar.

## Tech Stack

| Layer | Technology | Version / Notes |
|---|---|---|
| Runtime | Python | 3.11 (3.8+ supported) |
| Web framework | Flask, Werkzeug, Jinja2 | 3.1.3 / 3.1.9 / 3.1.6 |
| Database | SQLite 3 | Automatic incremental migration on startup |
| Frontend | HTML5, CSS3, JavaScript | No build step; XMLHttpRequest uploads |
| Image processing | Pillow | 12.3.0 |
| Payments | WeChat Pay Native, Alipay Face-to-Face | Test mode supported |
| Production | Gunicorn, systemd, Nginx | See DEPLOY.md |
| Security | ufw, Certbot | Firewall and HTTPS certificates |
| Client | Electron (separate project) | Connects via REST API |

## License

### This Project

Source code is released under the [MIT License](LICENSE), Copyright 2026 Threstore. You may freely use, copy, modify, merge, publish, distribute, sublicense or sell copies of the software, provided the copyright notice and license text are retained. The software is provided "as is", without warranty of any kind, express or implied.

### Third-Party Components

Open-source components used by the project remain under their respective licenses, with copyright held by their original authors. This project references them only through package managers and does not modify their source:

| Component | Purpose | License |
|---|---|---|
| Flask / Werkzeug / Jinja2 | Web framework and template engine | BSD-3-Clause |
| requests | Payment gateway HTTP callbacks | Apache-2.0 |
| Pillow | Image processing | HPND |
| Gunicorn | Production WSGI server | MIT |
| Nginx / Certbot / ufw | Reverse proxy, certificates and firewall | BSD-2-Clause / Apache-2.0 / GPL-2.0 |

### Trademarks and Assets

Steam is a trademark of Valve Corporation; TapTap is a trademark of X.D. Network Inc.; WeGame is a trademark of Tencent. This project is not affiliated with these companies. The interface layout is for reference only and contains no source code, trademark artwork or proprietary assets from them. WeChat Pay is a trademark of Tencent, and Alipay is a trademark of Ant Group. Before integrating real payments, obtain merchant credentials from the respective platforms and comply with their agreements.

Titles, images, text and reviews on the platform are uploaded by users, who are responsible for their legality. This project assumes no liability for user-generated content.

### Payments and Compliance

The payment gateways in `payment.py` only provide integration capability and run in test mode by default; they do not collect or hold real funds. In production, merchant IDs, keys and callback URLs are configured by the site administrator in the admin console. Please complete business registration and tax handling in accordance with local regulations.

The site's About page (`/about`) provides the same copyright notice.

## Contributing

Issues and pull requests are welcome.

1. Fork this repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "feat: add something"`
4. Push the branch: `git push origin feature/your-feature`
5. Open a Pull Request

Please ensure new code includes clear comments and follows the black/gray gradient design language.

## Star History

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=Threstore-Studio/Threstore&type=Date&theme=dark">
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=Threstore-Studio/Threstore&type=Date&theme=light">
  <img src="https://api.star-history.com/svg?repos=Threstore-Studio/Threstore&type=Date" alt="Star History Chart">
</picture>
