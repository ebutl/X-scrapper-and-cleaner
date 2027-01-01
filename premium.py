# Premium emoji helper — wraps a char in <emoji id="..."> when an ID is known.
# If an ID is invalid, Telegram ignores the tag and renders the plain char.
# Swap IDs here if you want different premium emojis.

PREMIUM_EMOJI = {
    "check":  ("5368324170671202286", "✅"),
    "cross":  ("5210952531676504517", "❌"),
    "fire":   ("5443038323964482962", "🔥"),
    "bolt":   ("5456140674028019486", "⚡"),
}


def p(key: str) -> str:
    """Return HTML snippet for premium emoji, or plain char fallback."""
    entry = PREMIUM_EMOJI.get(key)
    if not entry:
        return ""
    eid, char = entry
    if eid:
        return f'<emoji id="{eid}">{char}</emoji>'
    return char


# Plain unicode (non-premium) for everything else
EMOJI = {
    "star":   "⭐",
    "scrape": "📡",
    "clean":  "🧹",
    "file":   "📄",
    "user":   "👤",
    "lock":   "🔐",
    "key":    "🔑",
    "gear":   "⚙️",
    "chart":  "📊",
    "clock":  "🕐",
    "chat":   "💬",
    "group":  "👥",
    "bot":    "🤖",
    "channel": "📺",
    "phone":  "📱",
    "code":   "🔢",
    "list":   "📋",
    "admin":  "👑",
    "warn":   "⚠️",
    "info":   "ℹ️",
    "out":    "🚪",
    "plus":   "➕",
    "trash":  "🗑️",
    "back":   "⬅️",
}
