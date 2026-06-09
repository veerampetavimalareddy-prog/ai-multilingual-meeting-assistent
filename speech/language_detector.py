from langdetect import detect


LANGUAGE_MAP = {
    "en": "English",
    "te": "Telugu",
    "hi": "Hindi",
    "ta": "Tamil",
    "kn": "Kannada",
    "ml": "Malayalam"
}


def detect_language(text):
    """
    Detect language from text.

    Args:
        text (str)

    Returns:
        str
    """

    try:
        code = detect(text)

        return LANGUAGE_MAP.get(
            code,
            f"Unknown ({code})"
        )

    except Exception:
        return "Language Detection Failed"


if __name__ == "__main__":
    sample = "నమస్కారం అందరికీ"

    print(detect_language(sample))