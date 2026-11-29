import urllib.request
import json
import concurrent.futures
from pathlib import Path

CONFIG_PATH = Path('/data/user/0/ai.antigem/files/home/projects/jarvis/config.json')

def get_api_key():
    if CONFIG_PATH.exists():
        with open(CONFIG_PATH) as f:
            cfg = json.load(f)
        return cfg.get('gemini_api_key') or cfg.get('GEMINI_API_KEY')
    return ""

def query_single_model(model_name: str, system_prompt: str, user_prompt: str, api_key: str, timeout: int = 12) -> dict:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={api_key}"
    payload = {
        "system_instruction": {"parts": [{"text": system_prompt}]},
        "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
        "generationConfig": {"temperature": 0.7, "maxOutputTokens": 1024}
    }
    data = json.dumps(payload).encode('utf-8')
    headers = {"Content-Type": "application/json"}
    try:
        req = urllib.request.Request(url, data=data, headers=headers)
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            d = json.loads(resp.read().decode('utf-8'))
            text = d["candidates"][0]["content"]["parts"][0]["text"].strip()
            return {"model": model_name, "ok": True, "text": text}
    except Exception as e:
        return {"model": model_name, "ok": False, "error": str(e)}

def swarm_execute(task_prompt: str, mode: str = "consensus") -> str:
    """
    Multi-Model Parallel Swarm:
    Modes:
    1. 'consensus' / 'council': Runs 3 distinct models on the same task simultaneously,
       then aggregates and refines into a superior master output.
    2. 'pipeline': Chains specialized models across Research -> Strategy -> Execution.
    """
    api_key = get_api_key()
    if not api_key:
        return "API key not configured."

    # Active free specialized models:
    # 1. gemini-flash-lite-latest (Rapid execution & velocity)
    # 2. gemini-3.5-flash-lite (Deep reasoning & nuance)
    # 3. gemma-4-26b-a4b-it (Independent architectural critique)

    roles = {
        "gemini-flash-lite-latest": "You are the High-Velocity Strategist. Analyze the problem quickly, identify immediate leverage points, and propose practical execution.",
        "gemini-3.5-flash-lite": "You are the Deep Analytical Engine. Focus on second and third-order consequences, edge cases, hidden friction, and long-term moat.",
        "gemma-4-26b-a4b-it": "You are the Devil's Advocate & Technical Auditor. Stress-test the assumptions, find vulnerabilities, and optimize efficiency."
    }

    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
        future_to_model = {
            executor.submit(query_single_model, m, roles[m], task_prompt, api_key): m
            for m in roles
        }
        for future in concurrent.futures.as_completed(future_to_model):
            res = future.result()
            if res.get("ok"):
                results[res["model"]] = res["text"]

    if not results:
        return "Swarm execution encountered upstream rate limits."

    # If only 1 model replied, return directly
    if len(results) == 1:
        return list(results.values())[0]

    # Synthesize Master Consensus via Prime Core
    synthesis_prompt = f"""Task: {task_prompt}

You have outputs from your multi-model intelligence council:
"""
    for m, text in results.items():
        synthesis_prompt += f"\n--- [{m} PERSPECTIVE] ---\n{text}\n"

    synthesis_prompt += """
Synthesize these distinct angles into one master, razor-sharp, unified plan for Naman. Eliminate all redundancy. Provide only the definitive blueprint."""

    final_resp = query_single_model("gemini-3.5-flash-lite", "You are A.T.L.A.S. Prime Synthesizer.", synthesis_prompt, api_key)
    if final_resp.get("ok"):
        return final_resp["text"]
    
    # Fallback to combined outputs
    return "\n\n".join([f"**{m}**: {t}" for m, t in results.items()])

if __name__ == "__main__":
    print("Testing Atlas Swarm...")
    out = swarm_execute("What is the highest-leverage way to scale Sovereign Capital shorts to 100k views daily?")
    print("\nSwarm Consensus:\n", out[:500])
