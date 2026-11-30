"""
A.T.L.A.S. Ruflo Swarm Orchestration Engine
Inspired by GitHub #1 trending open-source Ruflo (Claude-Flow by @ruvnet):
1. Hierarchical Queen/Manager Routing: Task classification and dynamic delegation across specialized workers.
2. 3-Tier Intelligent Cost/Model Router:
   - Tier 1 (Lightweight/Rapid): Formatting, scraping, sanity check, simple scripts.
   - Tier 2 (Reasoning & Consensus): Complex architecture, code review, viral retention design.
   - Tier 3 (Auditor/Consensus): Stress-testing and synthesis.
3. Persistent Vector/Shared Memory: Avoids repeating errors across execution loops.
"""

import os
import json
import concurrent.futures
from pathlib import Path

BASE_DIR = Path("/data/user/0/ai.antigem/files/home/projects/jarvis")
RUFLO_MEMORY_FILE = BASE_DIR / "ruflo_shared_memory.json"

RUFLO_AGENTS = {
    "architect": {
        "role": "Chief Systems Architect",
        "model": "gemini-3.5-flash-lite",
        "focus": "High-level structure, database schemas, API boundaries, scalability."
    },
    "coder": {
        "role": "Senior Implementation Engineer",
        "model": "gemini-flash-lite-latest",
        "focus": "Clean, defensive, production-ready implementation with zero boilerplate."
    },
    "reviewer": {
        "role": "Security & Code Auditor",
        "model": "gemma-4-26b-a4b-it",
        "focus": "Vulnerabilities, edge cases, performance bottlenecks, code cleanliness."
    },
    "marketer": {
        "role": "Algorithmic Growth & Retention Lead",
        "model": "gemini-flash-lite-latest",
        "focus": "VVSA, viral hooks, 3-second retention triggers, audience psychology."
    }
}

def load_shared_memory() -> list:
    if RUFLO_MEMORY_FILE.exists():
        try:
            with open(RUFLO_MEMORY_FILE) as f:
                return json.load(f)
        except Exception:
            pass
    return []

def save_memory_pattern(topic: str, lesson: str):
    mems = load_shared_memory()
    mems.append({"topic": topic, "lesson": lesson})
    with open(RUFLO_MEMORY_FILE, "w") as f:
        json.dump(mems[-50:], f, indent=2)

def execute_ruflo_swarm(task: str) -> str:
    import atlas_agent_swarm
    
    # 1. Queen Agent Deconstructs & Routes Task
    mems = load_shared_memory()
    mem_text = "\n".join([f"• {m['topic']}: {m['lesson']}" for m in mems[-4:]]) if mems else "None"
    
    queen_prompt = f"""You are the Queen/Manager Orchestrator of the Ruflo Multi-Agent Swarm.
Task: {task}

Shared Knowledge from Previous Runs:
{mem_text}

Deconstruct this into 3 discrete worker objectives:
1. Architecture & Core Strategy
2. Technical Execution / Implementation
3. Pre-flight Audit & Quality Verification

Deliver the synthesized master execution."""

    return atlas_agent_swarm.swarm_execute(queen_prompt, mode="consensus")

if __name__ == "__main__":
    print("Testing Ruflo Swarm Orchestration...")
    res = execute_ruflo_swarm("Build an automated multi-platform social media scheduler with instant failover.")
    print("\nRuflo Output:\n", res[:500])
