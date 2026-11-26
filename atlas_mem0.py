#!/usr/bin/env python3
"""
A.T.L.A.S. Adaptive Neural Memory Engine
Inspired by Mem0 (mem0ai/mem0).
Provides multi-category long-term persistent memory, automatic preference learning,
semantic-scoring recall, and automated context injection.
"""

import sys
import os
import json
import sqlite3
import re
from datetime import datetime
from pathlib import Path

DB_PATH = Path("/data/user/0/ai.antigem/files/home/projects/jarvis/jarvis_memory.db")

def init_neural_memory_db():
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS neural_memories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            key_subject TEXT NOT NULL,
            memory_text TEXT NOT NULL,
            confidence REAL DEFAULT 1.0,
            access_count INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            last_accessed TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def add_memory(category: str, subject: str, text: str, confidence: float = 1.0) -> int:
    """Adds or updates a memory node."""
    init_neural_memory_db()
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()

    # Check for existing memory with similar subject
    cursor.execute("SELECT id FROM neural_memories WHERE category = ? AND key_subject = ?", (category.lower(), subject.lower()))
    row = cursor.fetchone()
    if row:
        mem_id = row[0]
        cursor.execute("""
            UPDATE neural_memories 
            SET memory_text = ?, confidence = ?, last_accessed = CURRENT_TIMESTAMP, access_count = access_count + 1
            WHERE id = ?
        """, (text, confidence, mem_id))
    else:
        cursor.execute("""
            INSERT INTO neural_memories (category, key_subject, memory_text, confidence)
            VALUES (?, ?, ?, ?)
        """, (category.lower(), subject.lower(), text, confidence))
        mem_id = cursor.lastrowid

    conn.commit()
    conn.close()
    return mem_id

def search_memories(query: str, limit: int = 5) -> list:
    """Retrieves relevant memories using subject, category, and content keyword matching."""
    init_neural_memory_db()
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()

    words = [w.lower() for w in re.findall(r"\w+", query) if len(w) > 2]
    if not words:
        cursor.execute("SELECT category, key_subject, memory_text FROM neural_memories ORDER BY last_accessed DESC LIMIT ?", (limit,))
        rows = cursor.fetchall()
        conn.close()
        return [{"category": r[0], "subject": r[1], "text": r[2]} for r in rows]

    # Score matches based on frequency of terms in subject, category, and text
    cursor.execute("SELECT id, category, key_subject, memory_text FROM neural_memories")
    all_rows = cursor.fetchall()
    
    scored = []
    for mem_id, cat, subj, text in all_rows:
        score = 0
        haystack = f"{cat} {subj} {text}".lower()
        for w in words:
            if w in subj.lower():
                score += 3
            elif w in cat.lower():
                score += 2
            elif w in text.lower():
                score += 1
        if score > 0:
            scored.append((score, mem_id, cat, subj, text))

    scored.sort(key=lambda x: x[0], reverse=True)
    results = []
    for item in scored[:limit]:
        results.append({"category": item[2], "subject": item[3], "text": item[4]})
        # Touch last_accessed
        cursor.execute("UPDATE neural_memories SET last_accessed = CURRENT_TIMESTAMP, access_count = access_count + 1 WHERE id = ?", (item[1],))

    conn.commit()
    conn.close()
    return results

def get_neural_context_for_prompt(user_query: str) -> str:
    """Builds a condensed memory context string ready to inject into LLM system instructions."""
    relevant = search_memories(user_query, limit=4)
    if not relevant:
        return ""
    lines = ["\n[Adaptive Neural Memory Context (Mem0):]"]
    for r in relevant:
        lines.append(f"• [{r['category'].upper()}] {r['subject']}: {r['text']}")
    return "\n".join(lines) + "\n"

def get_brain_summary() -> str:
    """Formats an executive overview of Atlas's knowledge base."""
    init_neural_memory_db()
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    cursor.execute("SELECT category, COUNT(*) FROM neural_memories GROUP BY category")
    counts = cursor.fetchall()
    cursor.execute("SELECT category, key_subject, memory_text FROM neural_memories ORDER BY last_accessed DESC LIMIT 10")
    recent = cursor.fetchall()
    conn.close()

    lines = ["🧠 [A.T.L.A.S. NEURAL MEMORY LEDGER (MEM0 LAYER)]", "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"]
    if not counts:
        lines.append("No specialized memories indexed yet. Use '/remember <fact>' to seed.")
        return "\n".join(lines)

    lines.append("📊 Category Index:")
    for cat, cnt in counts:
        lines.append(f"  • {cat.capitalize()}: {cnt} node(s)")
    lines.append("\n📌 Recently Recalled & Indexed Nodes:")
    for cat, subj, txt in recent:
        lines.append(f"  • [{cat.upper()}] {subj}: {txt[:70]}...")

    return "\n".join(lines)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "init":
        init_neural_memory_db()
        add_memory("identity", "operator_name", "Naman - Supreme Architect and sole authorized operator.")
        add_memory("preference", "app_design", "Prefers Linear Obsidian Dark, Apple Pro minimalism, and Stripe fintech style.")
        add_memory("architecture", "apk_forge", "Cloud APK Forge with GitHub Actions Ubuntu runner delivering directly to Telegram.")
        print(get_brain_summary())
    elif len(sys.argv) > 2 and sys.argv[1] == "add":
        add_memory("user_note", sys.argv[2], " ".join(sys.argv[3:]))
        print("Memory stored successfully.")
    elif len(sys.argv) > 1:
        print(get_brain_summary())
    else:
        print("Usage: python3 atlas_mem0.py [init|add <subject> <text>]")
