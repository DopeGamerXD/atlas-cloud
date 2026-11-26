#!/usr/bin/env python3
"""
A.T.L.A.S. Visual Craft & Design Suite
Incorporates:
1. heydamir/unslop: Anti-Slop UI Audit & Redesign Engine (strips purple glows, emoji clutter, vibecoded AI telltales)
2. kaankiziltug/logo-design-skill: Geometric Vector SVG Logo & Brandmark Generator
3. patch-gg/pixelfx: Procedural Pixel & Canvas Particle Effects Library for Games & Apps
"""

import sys
import os
import re
import json
import subprocess
from pathlib import Path

BASE_DIR = Path("/data/user/0/ai.antigem/files/home/projects/jarvis")
sys.path.insert(0, str(BASE_DIR))
import jarvis

# ==============================================================================
# 1. UNSLOP ENGINE (heydamir/unslop ARCHITECTURE)
# ==============================================================================
UNSLOP_DIRECTIVE = """
You are an elite Lead Product Designer operating under the 'unslop' protocol (by Damir Sokolovsky).
Your job is to take a vibecoded, AI-looking UI or screen and unslop it into a designed interface with real craft.

THE 6 TELLTALE SLOP SIGNS TO RUTHLESSLY REMOVE:
1. Gratuitous purple/cyan glowing neon gradients on backgrounds and cards.
2. Emojis as primary button and menu labels (e.g., '☀️ Briefing', '🚀 Launch', '📋 Tasks').
3. Excessive box-shadow glows on every border ('box-shadow: 0 0 20px ...').
4. Shouting copy and uppercase tracked labels on body text.
5. Uneven, chaotic spacing (replace with an exact 4/8/16/24/32px rhythm).
6. Competing bright chrome (make chrome quiet, leave ONE bright hero element).

DELIVERABLE:
1. THE AUDIT: List the exact slop signs found in the input.
2. DIRECTION: Set product character in 3 words (e.g. 'calm, exact, technical') and the world it belongs to.
3. UNSLOPPED DESIGN SPEC & CODE: The clean, production-ready HTML/CSS, Tailwind, or Android layout with quiet chrome, deliberate typography, and high craft.
Address Naman directly with executive design precision.
"""

def unslop_interface(input_text: str, api_key: str = "") -> str:
    """Audits and unsloops a screen, code snippet, or UI description."""
    key = api_key or jarvis.get_api_key()
    payload = json.dumps({
        "system_instruction": {"parts": [{"text": UNSLOP_DIRECTIVE}]},
        "contents": [{"role": "user", "parts": [{"text": f"Unslop this UI / screen:\n\n{input_text.strip()}"}]}],
        "generationConfig": {"temperature": 0.3, "maxOutputTokens": 1000}
    })

    models = ["gemini-3.5-flash-lite", "gemini-flash-latest", "gemini-3.6-flash"]
    for m in models:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={key}"
        try:
            res = subprocess.run(
                ["curl", "-s", "-m", "10", "-X", "POST", url, "-H", "Content-Type: application/json", "-d", payload],
                capture_output=True, text=True, timeout=12
            )
            if res.returncode == 0 and res.stdout:
                data = json.loads(res.stdout)
                if "candidates" in data and data["candidates"]:
                    return f"✨ [UNSLOP CRAFT ENGINE // DAMIR SOKOLOVSKY PROTOCOL]\n\n{data['candidates'][0]['content']['parts'][0]['text'].strip()}"
        except Exception:
            pass

    return "Unslop design engine temporarily busy, sir. Please retry in a moment."

# ==============================================================================
# 2. LOGO DESIGN ENGINE (kaankiziltug/logo-design-skill ARCHITECTURE)
# ==============================================================================
LOGO_DIRECTIVE = """
You are a Master Brand Identity & Vector Logo Designer.
Design an authentic, minimalist, high-craft SVG logo for Naman's brand or app.

RULES FOR WORLD-CLASS SVG LOGO CRAFT:
1. Geometric simplicity: Clean paths, circle-arcs, precise angles, and negative space.
2. Must scale down to 16x16px favicon and up to billboards without losing identity.
3. No blurry raster effects, no tacky generic AI swooshes or lightbulbs.
4. Output valid, standalone XML SVG code (`<svg viewBox="0 0 100 100" ...>`) with modern colors.
5. Provide:
   - Logo Concept & Geometry Story (2 sentences)
   - Clean SVG markup block
   - Color palette breakdown (Dark & Light backgrounds)
"""

def generate_brand_logo(brand_name: str, style_hint: str = "", api_key: str = "") -> str:
    """Generates a production-ready geometric SVG logo."""
    key = api_key or jarvis.get_api_key()
    prompt = f"Design a world-class vector SVG logo for:\nBrand Name: {brand_name.strip()}\nDesign Direction/Vibe: {style_hint.strip() or 'Minimalist, precision, tech luxury'}"
    
    payload = json.dumps({
        "system_instruction": {"parts": [{"text": LOGO_DIRECTIVE}]},
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.4, "maxOutputTokens": 900}
    })

    models = ["gemini-3.5-flash-lite", "gemini-flash-latest", "gemini-3.6-flash"]
    for m in models:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={key}"
        try:
            res = subprocess.run(
                ["curl", "-s", "-m", "10", "-X", "POST", url, "-H", "Content-Type: application/json", "-d", payload],
                capture_output=True, text=True, timeout=12
            )
            if res.returncode == 0 and res.stdout:
                data = json.loads(res.stdout)
                if "candidates" in data and data["candidates"]:
                    result = data["candidates"][0]["content"]["parts"][0]["text"].strip()
                    
                    # Extract SVG and save to disk if present
                    svg_match = re.search(r"<svg[\s\S]*?<\/svg>", result)
                    saved_path = ""
                    if svg_match:
                        safe_name = re.sub(r"[^\w-]", "_", brand_name.lower())
                        out_dir = BASE_DIR / "generated_logos"
                        out_dir.mkdir(exist_ok=True)
                        out_file = out_dir / f"{safe_name}_logo.svg"
                        out_file.write_text(svg_match.group(0), encoding="utf-8")
                        saved_path = f"\n\n💾 Standalone SVG saved to: `{out_file}`"

                    return f"🎨 [VECTOR LOGO DESIGN ENGINE]\nBrand: '{brand_name}'\n\n{result}{saved_path}"
        except Exception:
            pass

    return "Logo design engine temporarily busy, sir."

# ==============================================================================
# 3. PIXELFX PROCEDURAL CANVAS ENGINE (patch-gg/pixelfx ARCHITECTURE)
# ==============================================================================
PIXELFX_PRESETS = {
    "confetti": """
    // PixelFX Confetti Particle Burst
    function createConfettiBurst(canvasId) {
        const c = document.getElementById(canvasId);
        const ctx = c.getContext('2d');
        const colors = ['#6366F1', '#10B981', '#06B6D4', '#F59E0B', '#FAFAFA'];
        let particles = Array.from({length: 45}, () => ({
            x: c.width / 2, y: c.height / 2,
            vx: (Math.random() - 0.5) * 8, vy: (Math.random() - 0.8) * 8,
            size: Math.floor(Math.random() * 4) + 2,
            color: colors[Math.floor(Math.random() * colors.length)],
            life: 1.0
        }));
        function frame() {
            ctx.clearRect(0, 0, c.width, c.height);
            particles.forEach(p => {
                p.x += p.vx; p.y += p.vy; p.vy += 0.2; p.life -= 0.02;
                ctx.fillStyle = p.color;
                ctx.globalAlpha = Math.max(0, p.life);
                ctx.fillRect(Math.round(p.x), Math.round(p.y), p.size, p.size);
            });
            particles = particles.filter(p => p.life > 0);
            if (particles.length > 0) requestAnimationFrame(frame);
        }
        frame();
    }
    """,
    "energy_pulse": """
    // PixelFX Energy Pulse Wave
    function triggerEnergyPulse(canvasId) {
        const c = document.getElementById(canvasId);
        const ctx = c.getContext('2d');
        let r = 2;
        function step() {
            ctx.clearRect(0, 0, c.width, c.height);
            ctx.strokeStyle = '#6366F1';
            ctx.lineWidth = 2;
            ctx.beginPath();
            ctx.arc(c.width/2, c.height/2, r, 0, Math.PI * 2);
            ctx.stroke();
            r += 3;
            if (r < c.width/1.8) requestAnimationFrame(step);
            else ctx.clearRect(0, 0, c.width, c.height);
        }
        step();
    }
    """
}

def get_pixelfx_snippet(fx_name: str) -> str:
    """Returns procedural pixel canvas animation snippet."""
    key = fx_name.strip().lower()
    if key in PIXELFX_PRESETS:
        return f"🎮 [PIXELFX CODE SNIPPET: {key.upper()}]\n```javascript{PIXELFX_PRESETS[key]}\n```"
    
    available = ", ".join(PIXELFX_PRESETS.keys())
    return f"Effect '{fx_name}' not found. Available presets: {available}. Or request a custom pixel shader."

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "unslop":
        print(unslop_interface(" ".join(sys.argv[2:])))
    elif len(sys.argv) > 2 and sys.argv[1] == "logo":
        brand = sys.argv[2]
        style = " ".join(sys.argv[3:]) if len(sys.argv) > 3 else ""
        print(generate_brand_logo(brand, style))
    elif len(sys.argv) > 2 and sys.argv[1] == "fx":
        print(get_pixelfx_snippet(sys.argv[2]))
    else:
        print("Usage: python3 atlas_design_suite.py [unslop <text> | logo <brand> <vibe> | fx <name>]")
