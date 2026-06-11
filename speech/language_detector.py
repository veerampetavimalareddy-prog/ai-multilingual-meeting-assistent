try:
    from langdetect import DetectorFactory, detect
    from langdetect.lang_detect_exception import LangDetectException

    DetectorFactory.seed = 0
except ImportError:
    detect = None
    LangDetectException = Exception


LANGUAGE_MAP = {
    "en": "English",
    "te": "Telugu",
    "hi": "Hindi",
    "ta": "Tamil",
    "kn": "Kannada",
    "ml": "Malayalam",
}

UNICODE_LANGUAGE_RANGES = {
    "te": ((0x0C00, 0x0C7F),),
    "hi": ((0x0900, 0x097F),),
    "ta": ((0x0B80, 0x0BFF),),
    "kn": ((0x0C80, 0x0CFF),),
    "ml": ((0x0D00, 0x0D7F),),
}


def _detect_from_script(text):
    counts = {}

    for char in text:
        codepoint = ord(char)
        for language_code, ranges in UNICODE_LANGUAGE_RANGES.items():
            if any(start <= codepoint <= end for start, end in ranges):
                counts[language_code] = counts.get(language_code, 0) + 1

    if counts:
        return max(counts, key=counts.get)

    latin_letters = sum(char.isalpha() and char.isascii() for char in text)
    if latin_letters:
        return "en"

    return None


def detect_language(text):
    clean_text = text.strip()

    if not clean_text:
        raise ValueError("Add transcript text before detecting language.")

    code = None

    if detect is not None:
        try:
            code = detect(clean_text)
        except LangDetectException:
            code = None

    if code not in LANGUAGE_MAP:
        code = _detect_from_script(clean_text)

    return LANGUAGE_MAP.get(code, f"Unknown ({code})")


if __name__ == "__main__":
    print(detect_language("Hello everyone, today we will discuss the timeline."))
