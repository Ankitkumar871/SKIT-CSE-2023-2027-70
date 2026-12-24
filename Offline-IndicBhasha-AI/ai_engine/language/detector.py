import unicodedata


def detect_language(text: str) -> dict:
    """Detect only English and Hindi."""

    if not isinstance(text, str) or not text.strip():
        return {
            "language": "unknown",
            "confidence": 0.0,
            "reason": "Empty input"
        }

    text = unicodedata.normalize("NFC", text.strip())

    devanagari_count = sum(
        "\u0900" <= char <= "\u097f" for char in text
    )
    latin_count = sum(
        "a" <= char.lower() <= "z" for char in text
    )

    if devanagari_count == 0 and latin_count == 0:
        return {
            "language": "unknown",
            "confidence": 0.0,
            "reason": "Unsupported script"
        }

    if devanagari_count > 0:
        return {
            "language": "hi",
            "confidence": 0.95,
            "reason": "Devanagari script detected"
        }

    return {
        "language": "en",
        "confidence": 0.95,
        "reason": "Latin script detected"
    }
