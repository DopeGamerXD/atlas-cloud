import re

def detect_autonomous_intent(text: str) -> tuple[str, str]:
    """
    Evaluates raw natural language input and dynamically maps it to the
    highest-leverage underlying autonomous subsystem without requiring slash commands.
    
    Returns: (detected_subsystem, transformed_argument)
    Subsystems: 'ruflo', 'swarm', 'shorts', 'apk', 'briefing', 'general_chat'
    """
    clean = text.strip()
    lower = clean.lower()

    # Ignore trivial chat or greetings
    if len(clean.split()) < 3 and not any(k in lower for k in ["status", "briefing", "clip", "apk", "shorts"]):
        return ("general_chat", clean)

    # 1. Complex Architectural & Systems Engineering Intent -> Ruflo Swarm
    # Triggered by keywords: "build an automated...", "architect a system...", "create a platform...", "build an engine..."
    ruflo_triggers = [
        r"\b(?:build|architect|engineer|create|develop|spin up|set up)\s+(?:an?\s+)?(?:automated|autonomous|multi-platform|end-to-end|failover|scalable|distributed|system|pipeline|platform|scheduler|engine|framework|infrastructure)\b",
        r"\b(?:ruflo|orchestrate|multi-agent|swarm)\b"
    ]
    for pattern in ruflo_triggers:
        if re.search(pattern, lower):
            return ("ruflo", clean)

    # 2. Multi-Perspective Debate / Consensus Intent -> Swarm Council
    swarm_triggers = [
        r"\b(?:what is the best strategy|compare different angles|debate this|run a council|multi-model|evaluate trade-offs|stress-test this idea)\b",
        r"\b(?:swarm|council)\b"
    ]
    for pattern in swarm_triggers:
        if re.search(pattern, lower):
            return ("swarm", clean)

    # 3. Android APK Compilation Intent -> APK Forge
    apk_triggers = [
        r"\b(?:build|forge|compile|generate|create)\s+(?:an?\s+)?(?:android\s+)?apk\b",
        r"\b(?:make this into an apk|compile native app)\b"
    ]
    for pattern in apk_triggers:
        if re.search(pattern, lower):
            return ("apk", clean)

    # 4. Video Clipping & Shorts Intent -> Shorts Forge
    shorts_triggers = [
        r"\b(?:clip this|make a short|cut a reel|generate a vertical video|turn this into a short|extract viral moment)\b",
        r"https?://(?:www\.)?(?:youtube\.com/watch|youtu\.be/)"
    ]
    for pattern in shorts_triggers:
        if re.search(pattern, lower):
            return ("shorts", clean)

    # 5. Executive Briefing / Status Intent
    briefing_triggers = [
        r"\b(?:give me a status report|morning briefing|system status|how are our systems looking|full briefing)\b"
    ]
    for pattern in briefing_triggers:
        if re.search(pattern, lower):
            return ("briefing", clean)

    return ("general_chat", clean)

if __name__ == "__main__":
    test_phrases = [
        "build an automated multi-platform social media schedular with instant failover",
        "Hey Atlas how are you doing today?",
        "clip this video: https://youtube.com/watch?v=123",
        "give me a status report",
        "stress-test this idea about launching a high-ticket newsletter"
    ]
    for p in test_phrases:
        intent, arg = detect_autonomous_intent(p)
        print(f"[{intent:12}] <- {p}")
