def detect_language(text: str) -> str:
    # Lightweight script heuristic; Bhojpuri and Hindi both use Devanagari.
    if any("\u0900" <= ch <= "\u097f" for ch in text):
        return "hi_or_bho"
    return "en"
