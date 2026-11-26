#!/usr/bin/env python3
"""
A.T.L.A.S. Founder Suite (Executive Venture Architecture)
Trained on:
- Alex Hormozi ($100M Offers & $100M Leads)
- Peter Thiel (Zero to One - Monopoly & Secret Truths)
- Steve Jobs (Product Taste, Simplicity & User Delight)
- Virtual CFO (Unit Economics, Break-Even & Contribution Margins)
- Simulated Consumer Buying Panel (Objection Dissection & Purchase Velocity)
"""

import sys
import os
import json
import re
import urllib.request
import urllib.error
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def get_api_key() -> str:
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    if key:
        return key
    cfg = BASE_DIR / "config.json"
    if cfg.exists():
        try:
            return json.loads(cfg.read_text(encoding="utf-8")).get("gemini_api_key", "").strip()
        except Exception:
            pass
    return ""

BOARD_SYSTEM_DIRECTIVE = """
You are the Executive Board of Directors for Naman, composed of three titans:
1. Alex Hormozi (The Offer & Value Equation Lens):
   - Value = (Dream Outcome x Perceived Likelihood of Achievement) / (Time Delay x Effort & Sacrifice).
   - Demand, Pricing power, Grand slam stack, Risk reversal guarantees.
2. Peter Thiel (The Zero to One Monopoly Lens):
   - Is it 10x better than the status quo?
   - What important truth do very few people agree with you on?
   - Defensibility: Network effects, proprietary advantage, economies of scale, brand.
3. Steve Jobs (The Product & Taste Lens):
   - Is it insanely simple? Does it spark visceral user desire?
   - Ruthless focus: What 80% of bloat should be chopped off?

Structure your verdict cleanly:
- HORMOZI LENS: Score (1-10), Offer critique, Value Equation bottlenecks.
- THIEL LENS: Score (1-10), Defensibility, 10x advantage check.
- JOBS LENS: Score (1-10), UX simplicity, visceral appeal.
- FATAL KILL-RISK: The #1 hidden flaw that would kill this business.
- FINAL BOARD VOTE: [FUND], [FUND WITH CONDITIONS], or [PASS] with a 2-sentence rationale.
Address Naman directly with executive candor.
"""

OFFER_SYSTEM_DIRECTIVE = """
You are Alex Hormozi acting as Chief Offer Architect for Naman.
Take the business/app idea and forge a "$100M Grand Slam Offer" so good people feel stupid saying no:
1. THE DREAM OUTCOME: Clear, measurable transformational end result.
2. THE TIME & EFFORT DESTROYER: How this eliminates 90% of the friction and waiting.
3. THE HIGH-VALUE BONUS STACK: 3 disproportionately high-value bonuses that cost $0 to deliver.
4. THE IRONCLAD GUARANTEE: Unconditional or performance-based risk reversal the CFO can afford.
5. SCARCITY & URGENCY ANCHOR: Genuine ethical reason why they must take action now.
6. THE IRRESISTIBLE NAME & HOOK: Magnet headline.
Keep it punchy, practical, and commercial.
"""

PRICING_SYSTEM_DIRECTIVE = """
You are the Strategic Pricing Director for Naman.
Apply the Van Westendorp Price Sensitivity and SaaS Pricing Ladder models:
1. VAN WESTENDORP SPECTRUM:
   - Too Cheap (buyers doubt quality): $X
   - Bargain (instant impulse buy): $X
   - Premium / Getting Expensive (requires justification): $X
   - Too Expensive (conversion drops to zero): $X
2. THE 3-TIER PRICING LADDER:
   - TIER 1: Starter / Solo (Low friction entry)
   - TIER 2: Pro / Growth (The 'No-Brainer' Anchor where 70% of buyers go)
   - TIER 3: VIP / Executive (High margin, bespoke access/custom integration)
3. IMMEDIATE OPENING PRICE RECOMMENDATION: Exact number to launch with today.
"""

CFO_SYSTEM_DIRECTIVE = """
You are the Chief Financial Officer (CFO) for Naman.
Dissect the unit economics of this business/app:
1. REVENUE PER UNIT / USER (ARPU / LTV)
2. ESTIMATED DIRECT COST OF DELIVERY (COGS / Hosting / APIs / Stripe fee)
3. CONTRIBUTION MARGIN %
4. ESTIMATED CUSTOMER ACQUISITION COST (CAC) & LTV:CAC RATIO
5. BREAK-EVEN VELOCITY: How many paying clients/subscribers needed per month to cover all costs.
6. FINANCIAL STRESS-TEST: What happens if sales come in at 50% of expected and churn is double?
Deliver honest, rigorous financial reality.
"""

CONSUMER_PANEL_DIRECTIVE = """
You are running a simulated panel of 5 distinct prospective buyers for Naman's target idea:
1. Skeptical Budget-Conscious Buyer (tight wallet, hates recurring subscriptions)
2. High-Income Executive (values time over money, wants instant results)
3. Mainstream Consumer (wants effortless, aesthetic, easy-to-use experience)
4. Power User / Specialist (cares about deep customization, specs, and export)
5. Impulsive Trend Seeker (buys on hype, social proof, and viral appeal)

For each persona:
- Would they buy? [YES / MAYBE / NO]
- Exact objection in their own words.
- What one tweak would flip their answer to an enthusiastic YES.
Tally the final purchase conversion rate (% of panel that bought).
"""

def execute_founder_query(prompt: str, directive: str, api_key: str = "") -> str:
    key = api_key or get_api_key()
    payload = json.dumps({
        "system_instruction": {"parts": [{"text": directive}]},
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.4, "maxOutputTokens": 1000}
    }).encode("utf-8")

    models = ["gemini-3.5-flash-lite", "gemini-2.5-flash", "gemini-1.5-flash"]
    for m in models:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={key}"
        try:
            req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=12) as res:
                data = json.loads(res.read().decode("utf-8"))
                if "candidates" in data and data["candidates"]:
                    return data["candidates"][0]["content"]["parts"][0]["text"].strip()
        except Exception:
            continue

    return "Founder analysis service temporarily occupied. Please retry in a moment, sir."

def test_business_idea(idea: str, api_key: str = "") -> str:
    clean_idea = idea.strip()
    analysis = execute_founder_query(f"Evaluate this venture/app idea:\n\n{clean_idea}", BOARD_SYSTEM_DIRECTIVE, api_key)
    return f"🏛️ [FOUNDER BOARD OF DIRECTORS: HORMOZI // THIEL // JOBS]\nTarget: '{clean_idea}'\n\n{analysis}"

def build_grand_slam_offer(idea: str, api_key: str = "") -> str:
    clean_idea = idea.strip()
    analysis = execute_founder_query(f"Design a $100M Grand Slam Offer for:\n\n{clean_idea}", OFFER_SYSTEM_DIRECTIVE, api_key)
    return f"💎 [HORMOZI GRAND SLAM OFFER FORGE]\nTarget: '{clean_idea}'\n\n{analysis}"

def run_pricing_strategy(idea: str, api_key: str = "") -> str:
    clean_idea = idea.strip()
    analysis = execute_founder_query(f"Build a pricing strategy and ladder for:\n\n{clean_idea}", PRICING_SYSTEM_DIRECTIVE, api_key)
    return f"🏷️ [FOUNDER PRICING LADDER & SENSITIVITY]\nTarget: '{clean_idea}'\n\n{analysis}"

def run_cfo_audit(idea: str, api_key: str = "") -> str:
    clean_idea = idea.strip()
    analysis = execute_founder_query(f"Audit unit economics and break-even for:\n\n{clean_idea}", CFO_SYSTEM_DIRECTIVE, api_key)
    return f"📊 [CFO UNIT ECONOMICS & BREAK-EVEN AUDIT]\nTarget: '{clean_idea}'\n\n{analysis}"

def run_buyer_panel(idea: str, api_key: str = "") -> str:
    clean_idea = idea.strip()
    analysis = execute_founder_query(f"Run a 5-persona consumer panel on:\n\n{clean_idea}", CONSUMER_PANEL_DIRECTIVE, api_key)
    return f"👥 [SIMULATED BUYER CONSUMER PANEL]\nTarget: '{clean_idea}'\n\n{analysis}"

def handle_founder_command(cmd: str, api_key: str = "") -> str:
    lower = cmd.strip().lower()
    if lower.startswith("/offer"):
        idea = cmd[6:].strip() or "General business concept"
        return build_grand_slam_offer(idea, api_key)
    elif lower.startswith("/pricing"):
        idea = cmd[8:].strip() or "General business concept"
        return run_pricing_strategy(idea, api_key)
    elif lower.startswith("/cfo"):
        idea = cmd[4:].strip() or "General business concept"
        return run_cfo_audit(idea, api_key)
    elif lower.startswith("/panel"):
        idea = cmd[6:].strip() or "General business concept"
        return run_buyer_panel(idea, api_key)
    elif lower.startswith("/founder"):
        idea = cmd[8:].strip() or "General business concept"
        return test_business_idea(idea, api_key)
    return test_business_idea(cmd, api_key)

if __name__ == "__main__":
    if len(sys.argv) > 2:
        action = sys.argv[1]
        query = " ".join(sys.argv[2:])
        if action == "board":
            print(test_business_idea(query))
        elif action == "offer":
            print(build_grand_slam_offer(query))
        elif action == "pricing":
            print(run_pricing_strategy(query))
        elif action == "cfo":
            print(run_cfo_audit(query))
        elif action == "panel":
            print(run_buyer_panel(query))
    elif len(sys.argv) > 1:
        print(test_business_idea(sys.argv[1]))
    else:
        print("Usage: python3 atlas_founder.py [board|offer|pricing|cfo|panel] <idea>")
