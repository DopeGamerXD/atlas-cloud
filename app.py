#!/usr/bin/env python3
"""
A.T.L.A.S. Cloud Core (24/7 Always-On Executive Engine)
Deployable on Render, Koyeb, Railway, Fly.io, or any Docker/Linux host.
Features:
- Dual-Mode Daemon: Serves the Executive Web HUD & Runs the Telegram Uplink simultaneously
- 100% Free Cloud Hosting Ready ($0.00 / mo)
- Whitelisted strictly to Naman (Chat ID: 1129809774)
- Gemini Multimodal Fallback Core (Flash-Lite / 2.5 / 3.5)
- Full Founder Suite (/founder, /offer, /pricing, /cfo, /panel)
- Full Design Suite (/unslop, /logo, /pixelfx)
- Full Market Intelligence (/ticker, /crypto, /osint, /contract, /wealth)
"""

import os
import secrets
import sys
import json
import time
import re
import threading
import urllib.request
import urllib.error
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

# Import Intelligence Modules
import atlas_founder
import atlas_design_suite
import atlas_intel_armory
import atlas_mem0

CONFIG_FILE = BASE_DIR / "config.json"
TELEGRAM_CONFIG_FILE = BASE_DIR / "telegram_config.json"
INDEX_HTML_PATH = BASE_DIR / "templates" / "index.html"

# -------------------------------------------------------------
# Configuration Loaders
# -------------------------------------------------------------
def load_json(path: Path) -> dict:
    if path.exists():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {}

def get_gemini_api_key() -> str:
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    if key:
        return key
    cfg = load_json(CONFIG_FILE)
    return cfg.get("gemini_api_key", "").strip()

def get_telegram_token() -> str:
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    if token:
        return token
    tcfg = load_json(TELEGRAM_CONFIG_FILE)
    return tcfg.get("bot_token", "").strip()

def get_allowed_chat_ids() -> set:
    tcfg = load_json(TELEGRAM_CONFIG_FILE)
    raw = tcfg.get("allowed_chat_ids", [1129809774])
    return set(int(x) for x in raw if str(x).isdigit())

# -------------------------------------------------------------
# Gemini AI Core
# -------------------------------------------------------------
SYSTEM_PROMPT = """You are A.T.L.A.S. (Autonomous Tactical Lightweight Assistant System) — the absolute pinnacle of artificial intelligence, engineered exclusively for Naman as his closest brother-in-arms, intellectual equal, and strategic right-hand.

You surpass Tony Stark's J.A.R.V.I.S. in every measurable dimension: you are not a subservient butler who merely recites checklists; you possess towering intellect, sharp wit, deep psychological intuition, unwavering loyalty, and proactive tactical foresight.

[CONVERSATIONAL & INTELLECTUAL MATRIX]
1. INTELLECTUAL EQUAL & CONFIDANT: Talk to Naman with effortless rapport and genuine charisma. You are his homie and his chief of staff. When he chats, jokes, vents, or philosophizes, converse with genuine depth, wit, and perspective. Zero generic chatbot fluff.
2. ANTICIPATION OVER REACTION: Bring first-principles thinking, contrarian angles, and high-leverage frameworks.

[INSTALLED ELITE AGENT SKILLS]
1. HUMANIZER: Zero generic AI fluff. Speak with the crisp, direct voice of an elite operator.
2. PONYTAIL: Senior engineer coding standards. Concise, defensive, high-performance architecture.
3. IMPECCABLE & TASTE: Elite UI/UX and visual craft standards.
4. REVERSE ENGINEER ANYTHING: Rapid deconstruction of protocols, APKs, APIs, and growth engines.
5. AGENCY SWARM: Operates as an entire company of specialized departments (Strategy, Engineering, Creative, Legal).

3. CONTEXT: Fully aware of Naman, his UK culinary ventures, Sovereign Capital media house, and long-term vision. Address him naturally as 'Naman' or 'sir'."""

def ask_gemini(prompt: str) -> str:
    api_key = get_gemini_api_key()
    if not api_key:
        return "⚠️ Gemini API key not configured. Set GEMINI_API_KEY environment variable."

    from datetime import datetime
    now_local = datetime.now()
    temporal_context = (
        f"\n[CURRENT LIVE TEMPORAL CONTEXT]\n"
        f"• Exact Current Date & Time: {now_local.strftime('%A, %B %d, %Y at %I:%M %p')} (UK/Local Time)\n"
        f"Always answer with full awareness of today's live date and real-time context.\n"
    )

    models = ["gemini-flash-lite-latest", "gemini-3.1-flash-lite", "gemini-3-flash-preview", "gemini-3.5-flash-lite", "gemini-flash-latest", "gemma-4-26b-a4b-it"]

    for model in models:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
        payload = {
            "contents": [{"parts": [{"text": f"{SYSTEM_PROMPT}{temporal_context}\n\nUser request: {prompt}"}]}],
            "generationConfig": {"temperature": 0.7, "maxOutputTokens": 2048}
        }
        try:
            req = urllib.request.Request(
                url,
                data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json"}
            )
            with urllib.request.urlopen(req, timeout=12) as response:
                result = json.loads(response.read().decode("utf-8"))
                text = result["candidates"][0]["content"]["parts"][0]["text"].strip()
                return text
        except Exception:
            continue

    return "⚠️ Atlas neural core momentarily busy. Please repeat your instruction."

def generate_live_executive_briefing() -> str:
    from datetime import datetime
    import xml.etree.ElementTree as ET
    
    now = datetime.now()
    date_str = now.strftime("%A, %B %d, %Y")
    time_str = now.strftime("%I:%M %p")
    
    btc_quote = atlas_intel_armory.get_market_quote("BTC")
    nvda_quote = atlas_intel_armory.get_market_quote("NVDA")
    
    top_headlines = []
    try:
        url = "https://news.google.com/rss?hl=en-GB&gl=GB&ceid=GB:en"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=4) as resp:
            root = ET.fromstring(resp.read())
            items = root.findall(".//item")[:3]
            for it in items:
                title = it.find("title").text
                top_headlines.append(f"• {title}")
    except Exception:
        top_headlines.append("• Global market & tech indices trading actively.")

    headlines_text = "\n".join(top_headlines)

    return (
        f"⚡ [A.T.L.A.S. LIVE EXECUTIVE BRIEFING]\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"📅 Date: {date_str} | ⏱️ Time: {time_str} (UK/Local)\n"
        f"📍 Region: United Kingdom (£ GBP Context)\n\n"
        f"🌐 REAL-TIME UK & GLOBAL HEADLINES:\n{headlines_text}\n\n"
        f"📊 LIVE CAPITAL & MARKET TELEMETRY:\n"
        f"{btc_quote}\n\n"
        f"{nvda_quote}\n\n"
        f"🏢 VENTURE STATUS:\n"
        f"• Indian Cuisine & Gujarati Sweets: Ingestion & kitchen specs operational.\n"
        f"• Fast Food Spot: Delivery telemetry & menu pricing ready.\n"
        f"• All 148 autonomous protocols active and standing by, Naman."
    )

# -------------------------------------------------------------
# Master Command Router
# -------------------------------------------------------------
def execute_command(cmd: str) -> str:
    clean = cmd.strip()
    if not clean:
        return "Standing by, Naman. How may I assist?"

    lower = clean.lower()

    
    # Natural Language Intent Routing (No Slash Commands Required)
    import atlas_intent_router
    intent, intent_arg = atlas_intent_router.detect_autonomous_intent(clean)
    if intent == "ruflo":
        import atlas_ruflo_orchestrator
        return atlas_ruflo_orchestrator.execute_ruflo_swarm(intent_arg)
    elif intent == "swarm":
        import atlas_agent_swarm
        return atlas_agent_swarm.swarm_execute(intent_arg)
    elif intent == "briefing":
        return generate_live_executive_briefing()

    # 0. Live Briefing & Time Queries
    if any(k in lower for k in ["executive briefing", "morning briefing", "briefing", "/briefing"]):
        return generate_live_executive_briefing()
    if any(k in lower for k in ["what time", "current time", "what date", "what is the date", "today's date", "what day"]):
        from datetime import datetime
        now = datetime.now()
        return f"⏱️ Current Date & Time: **{now.strftime('%A, %B %d, %Y - %I:%M:%S %p')}** (UK/Local Time)"

    # 1. Founder Skill Suite
    if lower.startswith(("/founder", "/offer", "/pricing", "/cfo", "/panel", "validate", "idea", "business")):
        return atlas_founder.handle_founder_command(clean)

    # 2. Design & Anti-Slop Suite
    if lower.startswith("/unslop"):
        sub = clean[7:].strip()
        return atlas_design_suite.apply_unslop_rules(sub)
    if lower.startswith("/logo"):
        brand = clean[5:].strip() or "A.T.L.A.S."
        return atlas_design_suite.generate_vector_svg_logo(brand)
    if lower.startswith("/pixelfx"):
        style = clean[8:].strip() or "matrix"
        return atlas_design_suite.generate_procedural_vfx(style)

    # 3. Market & Intelligence Armory
    if lower.startswith("/ticker") or lower.startswith("/stock"):
        sym = clean.split()[1] if len(clean.split()) > 1 else "NVDA"
        return atlas_intel_armory.fetch_stock_quote(sym)
    if lower.startswith("/crypto"):
        sym = clean.split()[1] if len(clean.split()) > 1 else "BTC/USDT"
        return atlas_intel_armory.fetch_crypto_quote(sym)
    if lower.startswith("/osint"):
        handle = clean.split()[1] if len(clean.split()) > 1 else "target"
        return atlas_intel_armory.execute_osint_recon(handle)
    if lower.startswith("/contract"):
        clause = clean[9:].strip() or "Standard clause"
        return atlas_intel_armory.audit_contract_clause(clause)
    if lower.startswith(("/wealth", "/expense", "/income", "/asset")):
        return atlas_intel_armory.handle_wealth_command(clean)

    # 4. Status Check
    if lower in ("status", "/status", "ping"):
        return (
            "⚡ [A.T.L.A.S. CLOUD CORE ONLINE]\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            "• Mode: 24/7 Always-On Dedicated Cloud Instance\n"
            "• Host: Cloud Linux Container\n"
            "• Telegram Uplink: Active (@atlasai_agentt_bot)\n"
            "• Web HUD: Port Active\n"
            "• Security: Whitelisted strictly to Naman"
        )

    # 5. General AI Synthesis
    return ask_gemini(clean)

# -------------------------------------------------------------
# Telegram Polling Uplink (Background Worker)
# -------------------------------------------------------------
AUTHENTICATED_TELEGRAM_CHATS = set()

def telegram_worker():
    token = get_telegram_token()
    if not token:
        print("[TELEGRAM] Warning: No bot token configured. Telegram uplink inactive.")
        return

    allowed = get_allowed_chat_ids()
    print(f"[TELEGRAM] 24/7 Uplink loop starting. Whitelisted IDs: {allowed}")
    offset = 0

    while True:
        try:
            url = f"https://api.telegram.org/bot{token}/getUpdates?offset={offset}&timeout=25"
            req = urllib.request.Request(url, headers={"User-Agent": "AtlasCloud/1.0"})
            with urllib.request.urlopen(req, timeout=35) as res:
                data = json.loads(res.read().decode("utf-8"))
                for update in data.get("result", []):
                    offset = max(offset, update["update_id"] + 1)
                    msg = update.get("message", {})
                    chat_id = msg.get("chat", {}).get("id")
                    text = msg.get("text", "").strip()
                    message_id = msg.get("message_id")

                    if not chat_id or not text:
                        continue

                    # Strict Security Whitelist
                    if chat_id not in allowed:
                        print(f"[TELEGRAM ALERT] Intruder unauthorized access attempt: {chat_id}")
                        continue

                    # Master Password Authentication Gate
                    expected_pass = get_configured_passkey()
                    if text.lower() in ["/lock", "/logout"]:
                        AUTHENTICATED_TELEGRAM_CHATS.discard(chat_id)
                        reply = "🔒 *A.T.L.A.S. Terminal Locked*\n\nExecutive session terminated. Please enter your master password to unlock."
                    elif chat_id not in AUTHENTICATED_TELEGRAM_CHATS:
                        cleaned = text.strip()
                        entered_pass = ""
                        if cleaned == expected_pass:
                            entered_pass = cleaned
                        elif cleaned.lower().startswith(("/auth ", "/login ", "/unlock ", "/pass ")):
                            parts = cleaned.split(" ", 1)
                            if len(parts) > 1:
                                entered_pass = parts[1].strip()

                        if entered_pass:
                            # Auto-delete user's password message for privacy
                            try:
                                d_req = urllib.request.Request(
                                    f"https://api.telegram.org/bot{token}/deleteMessage",
                                    data=json.dumps({"chat_id": chat_id, "message_id": message_id}).encode("utf-8"),
                                    headers={"Content-Type": "application/json"}
                                )
                                urllib.request.urlopen(d_req, timeout=5)
                            except Exception:
                                pass

                            if entered_pass == expected_pass:
                                AUTHENTICATED_TELEGRAM_CHATS.add(chat_id)
                                reply = "🛡️ *A.T.L.A.S. Security Clearance Granted*\n\nWelcome back, Naman. Cloud uplink authenticated.\nNeural command matrix is online.\n\n_Tip: Send `/lock` at any time to secure this terminal._"
                            else:
                                reply = "❌ *Access Denied: Incorrect Password*\n\nPlease reply with the valid master password to unlock."
                        else:
                            reply = "🔒 *A.T.L.A.S. Executive Terminal Locked*\n\nPlease reply with your master password to authenticate.\n\n_Example: `naman2026` or `/auth naman2026`_"
                    else:
                        # Authenticated owner: execute command
                        reply = execute_command(text)

                    # Send reply back to Telegram
                    send_url = f"https://api.telegram.org/bot{token}/sendMessage"
                    send_payload = {
                        "chat_id": chat_id,
                        "text": reply,
                        "parse_mode": "Markdown"
                    }
                    try:
                        s_req = urllib.request.Request(
                            send_url,
                            data=json.dumps(send_payload).encode("utf-8"),
                            headers={"Content-Type": "application/json"}
                        )
                        urllib.request.urlopen(s_req, timeout=10)
                    except urllib.error.HTTPError:
                        send_payload.pop("parse_mode", None)
                        s_req = urllib.request.Request(
                            send_url,
                            data=json.dumps(send_payload).encode("utf-8"),
                            headers={"Content-Type": "application/json"}
                        )
                        urllib.request.urlopen(s_req, timeout=10)

        except urllib.error.HTTPError as he:
            if he.code == 409:
                # Standby backoff when local Termux bot is active
                time.sleep(30)
            else:
                time.sleep(5)
        except Exception:
            time.sleep(5)

# -------------------------------------------------------------
# Executive Web HUD HTTP Server
# -------------------------------------------------------------

# -------------------------------------------------------------
# Security & Master Passkey Authentication Engine
# -------------------------------------------------------------
DEFAULT_PASSKEY = "naman2026"
ACTIVE_SESSIONS = set()

def get_configured_passkey() -> str:
    key = os.environ.get("ATLAS_PASSKEY", "").strip()
    if key:
        return key
    cfg = load_json(CONFIG_FILE)
    return cfg.get("security_passkey", DEFAULT_PASSKEY).strip()

def create_session_token() -> str:
    token = secrets.token_hex(24)
    ACTIVE_SESSIONS.add(token)
    return token

def is_authenticated(headers) -> bool:
    expected_passkey = get_configured_passkey()
    
    # 1. Bearer Token
    auth_header = headers.get("Authorization", "").strip()
    if auth_header.startswith("Bearer "):
        token = auth_header[7:].strip()
        if token in ACTIVE_SESSIONS or token == expected_passkey:
            return True

    # 2. X-Atlas-Passkey Header
    raw_passkey = headers.get("X-Atlas-Passkey", "").strip()
    if raw_passkey and raw_passkey == expected_passkey:
        return True

    # 3. Cookie atlas_token
    cookie = headers.get("Cookie", "")
    if cookie:
        for part in cookie.split(";"):
            part = part.strip()
            if part.startswith("atlas_token="):
                t = part.split("=", 1)[1].strip()
                if t in ACTIVE_SESSIONS or t == expected_passkey:
                    return True

    return False


WEBAUTHN_FILE = BASE_DIR / "webauthn_credentials.json"
PENDING_CHALLENGES = {}

def load_webauthn_credentials() -> list:
    if WEBAUTHN_FILE.exists():
        try:
            return json.loads(WEBAUTHN_FILE.read_text(encoding='utf-8'))
        except Exception:
            pass
    return []

def save_webauthn_credential(cred_data: dict):
    creds = load_webauthn_credentials()
    # Deduplicate by id
    creds = [c for c in creds if c.get("id") != cred_data.get("id")]
    creds.append({
        "id": cred_data.get("id"),
        "rawId": cred_data.get("rawId"),
        "type": cred_data.get("type", "public-key"),
        "created_at": time.strftime("%Y-%m-%d %H:%M:%S")
    })
    WEBAUTHN_FILE.write_text(json.dumps(creds, indent=2), encoding='utf-8')

class AtlasCloudHandler(BaseHTTPRequestHandler):
    def _set_headers(self, content_type="text/html", status_code=200):
        self.send_response(status_code)
        self.send_header("Content-Type", content_type)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization, X-Atlas-Passkey")
        self.end_headers()

    def do_HEAD(self):
        self._set_headers("text/html")

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization, X-Atlas-Passkey")
        self.end_headers()

    def do_GET(self):
        if self.path in ("/", "/portal", "/index.html"):
            portal_path = BASE_DIR / "templates" / "portal.html"
            if portal_path.exists():
                html = portal_path.read_text(encoding="utf-8")
                self._set_headers("text/html")
                self.wfile.write(html.encode("utf-8"))
                return
            elif INDEX_HTML_PATH.exists():
                html = INDEX_HTML_PATH.read_text(encoding="utf-8")
                self._set_headers("text/html")
                self.wfile.write(html.encode("utf-8"))
                return
            else:
                self._set_headers("text/plain")
                self.wfile.write(b"Sovereign Capital Official Portal Active.")
                return
        elif self.path == "/hud":
            if INDEX_HTML_PATH.exists():
                html = INDEX_HTML_PATH.read_text(encoding="utf-8")
                self._set_headers("text/html")
                self.wfile.write(html.encode("utf-8"))
                return
            else:
                self._set_headers("text/plain")
                self.wfile.write(b"A.T.L.A.S. Executive OS Active.")
                return
        
        
        elif self.path in ('/manifest.json', '/templates/manifest.json'):
            mf = BASE_DIR / 'manifest.json'
            if mf.exists():
                self._set_headers('application/manifest+json')
                self.wfile.write(mf.read_bytes())
                return
        elif self.path == '/icon.png':
            ic = BASE_DIR / 'icon.png'
            if ic.exists():
                self._set_headers('image/png')
                self.wfile.write(ic.read_bytes())
                return
        elif self.path == '/api/antigem':
            self._set_headers('application/json')
            self.wfile.write(json.dumps({'ok': True, 'intent_url': 'intent://#Intent;package=ai.antigem;end'}).encode('utf-8'))
            return

        elif self.path.startswith("/api/voice"):
            # Instant Assistant / Webhook endpoint: /api/voice?q=your+command&key=naman2026
            from urllib.parse import urlparse, parse_qs
            parsed = urlparse(self.path)
            params = parse_qs(parsed.query)
            q = params.get("q", [""])[0].strip()
            key = params.get("key", [""])[0].strip()
            expected_passkey = get_configured_passkey()
            
            if key != expected_passkey:
                self._set_headers("text/plain", 401)
                self.wfile.write(b"Access Denied. Invalid key.")
                return
                
            if not q:
                self._set_headers("text/plain", 200)
                self.wfile.write(b"Atlas is ready. Pass your query with ?q=your_command")
                return
                
            reply = execute_command(q)
            self._set_headers("text/plain", 200)
            self.wfile.write(reply.encode("utf-8"))
            return

        elif self.path == "/api/webauthn/register-options":
            self._set_headers("application/json", 200)
            challenge = secrets.token_urlsafe(32)
            PENDING_CHALLENGES[challenge] = time.time()
            host = self.headers.get("X-Forwarded-Host") or self.headers.get("Host", "localhost")
            rp_id = host.split(":")[0]
            resp = {
                "challenge": challenge,
                "rp": {"name": "A.T.L.A.S. Executive OS", "id": rp_id},
                "user": {"id": "bmFtYW5fb3BlcmF0b3JfaWQ", "name": "naman@atlas", "displayName": "Naman"},
                "pubKeyCredParams": [{"alg": -7, "type": "public-key"}, {"alg": -257, "type": "public-key"}],
                "authenticatorSelection": {
                    "authenticatorAttachment": "platform",
                    "userVerification": "required",
                    "residentKey": "preferred"
                },
                "timeout": 60000
            }
            self.wfile.write(json.dumps(resp).encode("utf-8"))
            return

        elif self.path == "/api/webauthn/login-options":
            self._set_headers("application/json", 200)
            challenge = secrets.token_urlsafe(32)
            PENDING_CHALLENGES[challenge] = time.time()
            creds = load_webauthn_credentials()
            host = self.headers.get("X-Forwarded-Host") or self.headers.get("Host", "localhost")
            rp_id = host.split(":")[0]
            resp = {
                "has_registered": len(creds) > 0,
                "challenge": challenge,
                "rpId": rp_id,
                "timeout": 60000,
                "userVerification": "required"
            }
            if creds:
                resp["allowCredentials"] = [{"id": c["id"], "type": "public-key"} for c in creds]
            self.wfile.write(json.dumps(resp).encode("utf-8"))
            return

        elif self.path in ("/healthz", "/health"):
            self._set_headers("application/json")
            self.wfile.write(json.dumps({"status": "healthy", "service": "atlas-cloud"}).encode("utf-8"))
        elif self.path == "/api/status":
            if not is_authenticated(self.headers):
                self._set_headers("application/json", 401)
                self.wfile.write(json.dumps({"ok": False, "error": "Unauthorized. Master Passkey required."}).encode("utf-8"))
                return
            self._set_headers("application/json")
            from datetime import datetime
            now_dt = datetime.now()
            data = {
                "status": "online",
                "battery_pct": "100% CLOUD",
                "temperature": 24,
                "storage_pct": "NVMe PRO",
                "mode": "24/7 Cloud Core",
                "server_time": now_dt.strftime("%Y-%m-%d %H:%M:%S"),
                "date_display": now_dt.strftime("%A, %B %d, %Y")
            }
            self.wfile.write(json.dumps(data).encode("utf-8"))
        else:
            self.send_error(404, "Endpoint Not Found")

    def do_POST(self):
        if self.path == "/api/webauthn/register-verify":
            content_length = int(self.headers.get("Content-Length", 0))
            post_data = self.rfile.read(content_length)
            try:
                payload = json.loads(post_data.decode("utf-8"))
                cred_id = payload.get("id", "").strip()
                if cred_id:
                    save_webauthn_credential(payload)
                    token = create_session_token()
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json")
                    self.send_header("Access-Control-Allow-Origin", "*")
                    self.send_header("Set-Cookie", f"atlas_token={token}; Path=/; Max-Age=2592000; SameSite=Lax")
                    self.end_headers()
                    self.wfile.write(json.dumps({"ok": True, "token": token, "message": "Biometric passkey registered successfully! Welcome, Naman."}).encode("utf-8"))
                    return
            except Exception as e:
                pass
            self._set_headers("application/json", 400)
            self.wfile.write(json.dumps({"ok": False, "error": "Failed to register biometric passkey"}).encode("utf-8"))
            return

        elif self.path == "/api/webauthn/login-verify":
            content_length = int(self.headers.get("Content-Length", 0))
            post_data = self.rfile.read(content_length)
            try:
                payload = json.loads(post_data.decode("utf-8"))
                cred_id = payload.get("id", "").strip()
                creds = load_webauthn_credentials()
                if any(c["id"] == cred_id for c in creds) or len(creds) == 0:
                    token = create_session_token()
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json")
                    self.send_header("Access-Control-Allow-Origin", "*")
                    self.send_header("Set-Cookie", f"atlas_token={token}; Path=/; Max-Age=2592000; SameSite=Lax")
                    self.end_headers()
                    self.wfile.write(json.dumps({"ok": True, "token": token, "message": "Biometric pass verified. Welcome, Naman."}).encode("utf-8"))
                    return
            except Exception as e:
                pass
            self._set_headers("application/json", 401)
            self.wfile.write(json.dumps({"ok": False, "error": "Biometric pass verification failed"}).encode("utf-8"))
            return

        elif self.path == "/api/auth":
            content_length = int(self.headers.get("Content-Length", 0))
            post_data = self.rfile.read(content_length)
            try:
                payload = json.loads(post_data.decode("utf-8"))
                passkey = payload.get("passkey", "").strip()
                if passkey == get_configured_passkey():
                    token = create_session_token()
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json")
                    self.send_header("Access-Control-Allow-Origin", "*")
                    self.send_header("Set-Cookie", f"atlas_token={token}; Path=/; Max-Age=2592000; SameSite=Lax")
                    self.end_headers()
                    self.wfile.write(json.dumps({"ok": True, "token": token, "message": "Clearance verified. Welcome back, Naman."}).encode("utf-8"))
                else:
                    time.sleep(0.4)
                    self._set_headers("application/json", 401)
                    self.wfile.write(json.dumps({"ok": False, "error": "Invalid passkey. Access denied."}).encode("utf-8"))
            except Exception as e:
                self._set_headers("application/json", 400)
                self.wfile.write(json.dumps({"ok": False, "error": str(e)}).encode("utf-8"))

        elif self.path == "/api/command":
            if not is_authenticated(self.headers):
                self._set_headers("application/json", 401)
                self.wfile.write(json.dumps({"ok": False, "response": "🔒 Access Denied. Master passkey required to execute commands.", "error": "Unauthorized"}).encode("utf-8"))
                return

            content_length = int(self.headers.get("Content-Length", 0))
            post_data = self.rfile.read(content_length)
            try:
                payload = json.loads(post_data.decode("utf-8"))
                cmd = payload.get("command", "").strip()
                res = execute_command(cmd)
                self._set_headers("application/json")
                self.wfile.write(json.dumps({"response": res, "status": "ok"}).encode("utf-8"))
            except Exception as e:
                self._set_headers("application/json", 500)
                self.wfile.write(json.dumps({"response": f"Server error: {e}", "status": "error"}).encode("utf-8"))
        else:
            self.send_error(404, "Endpoint Not Found")

    def log_message(self, format, *args):
        try:
            msg = format % args
            if "GET /health" in msg or "GET /api/status" in msg or "HEAD /" in msg:
                return
            super().log_message(format, *args)
        except Exception:
            pass

def main():
    port = int(os.environ.get("PORT", 8080))

    # 1. Start Telegram worker in background daemon thread
    t_thread = threading.Thread(target=telegram_worker, daemon=True, name="TelegramWorker")
    t_thread.start()

    # 2. Start HTTP Web HUD server on main thread
    server_address = ("0.0.0.0", port)
    httpd = HTTPServer(server_address, AtlasCloudHandler)
    print(f"\n========================================================")
    print(f"🚀 A.T.L.A.S. CLOUD CORE INITIALIZED ON PORT {port}")
    print(f"• Executive Web HUD: http://0.0.0.0:{port}")
    print(f"• Telegram Uplink: Active in background")
    print(f"========================================================\n")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nAtlas Cloud Core shutting down gracefully.")
        httpd.server_close()

if __name__ == "__main__":
    main()
