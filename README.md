# A.T.L.A.S. Cloud Core // 24/7 Always-On Executive Engine

Autonomous, high-performance personal AI companion engine engineered exclusively for **Naman**.

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/DopeGamerXD/atlas-cloud)
[![Deploy to Koyeb](https://www.koyeb.com/static/images/deploy/button.svg)](https://app.koyeb.com/deploy?type=git&repository=DopeGamerXD/atlas-cloud&branch=main&name=atlas-cloud)

---

## ⚡ Architecture & Features

- **24/7 Telegram Uplink**: Direct bi-directional connection with `@atlasai_agentt_bot` strictly whitelisted to Naman (`chat_id: 1129809774`).
- **Executive Web HUD**: Sleek Linear Obsidian & Apple Pro interface with real-time system metrics, conversation feed, and command chips.
- **Founder Skill Suite**: 11 commercial business validation and scaling frameworks (`/founder`, `/offer`, `/pricing`, `/cfo`, `/panel`).
- **Anti-Slop & Design Suite**: 9-pass UI redesign (`/unslop`), Vector SVG logo generation (`/logo`), and procedural VFX (`/pixelfx`).
- **Market & Tactical Armory**: Real-time stocks (`/ticker`), crypto (`/crypto`), OSINT (`/osint`), Contract clause risk auditing (`/contract`), and Personal wealth ledger (`/wealth`).
- **Zero Cost Cloud Native**: Designed to run 100% free forever on Render, Koyeb, Railway, or Fly.io with zero credit card required.

---

## 🚀 1-Click Cloud Deployment

### Option 1: Render (Recommended, Free Forever)
1. Click the **[Deploy to Render](https://render.com/deploy?repo=https://github.com/DopeGamerXD/atlas-cloud)** button above.
2. Sign in with GitHub (`DopeGamerXD`).
3. Click **Apply** / **Create Web Service**.
4. Done! You will receive a permanent HTTPS web address like `https://atlas-cloud-xxxx.onrender.com`.

### Option 2: Koyeb (Always-On Nano, Free)
1. Click the **[Deploy to Koyeb](https://app.koyeb.com/deploy?type=git&repository=DopeGamerXD/atlas-cloud&branch=main&name=atlas-cloud)** button above.
2. Sign in with GitHub.
3. Select the free **Nano** instance and click **Deploy**.
4. You will receive a permanent HTTPS URL like `https://atlas-cloud-dopegamerxd.koyeb.app`.

---

## 🔐 Environment Variables (Pre-configured)

| Variable | Description | Default |
| :--- | :--- | :--- |
| `GEMINI_API_KEY` | Google Gemini API Key | Loaded from `config.json` |
| `TELEGRAM_BOT_TOKEN` | Telegram Bot Token for Uplink | Loaded from `telegram_config.json` |
| `PORT` | Cloud Web Service Port | `8080` (or injected by cloud provider) |
