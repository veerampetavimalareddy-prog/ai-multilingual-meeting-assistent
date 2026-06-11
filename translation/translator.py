try:
    from deep_translator import GoogleTranslator, MyMemoryTranslator
except ImportError:
    GoogleTranslator = None
    MyMemoryTranslator = None

try:
    from langdetect import DetectorFactory, detect
    from langdetect.lang_detect_exception import LangDetectException

    DetectorFactory.seed = 0
except ImportError:
    detect = None
    LangDetectException = Exception


SUPPORTED_TARGET_LANGUAGES = {"en", "te", "hi", "ta", "kn", "ml"}
MYMEMORY_LANGUAGE_CODES = {
    "en": "en-US",
    "te": "te-IN",
    "hi": "hi-IN",
    "ta": "ta-IN",
    "kn": "kn-IN",
    "ml": "ml-IN",
}

UNICODE_LANGUAGE_RANGES = {
    "te": ((0x0C00, 0x0C7F),),
    "hi": ((0x0900, 0x097F),),
    "ta": ((0x0B80, 0x0BFF),),
    "kn": ((0x0C80, 0x0CFF),),
    "ml": ((0x0D00, 0x0D7F),),
}


def _detect_source_language(text):
    if detect is not None:
        try:
            return detect(text)
        except LangDetectException:
            pass

    counts = {}
    for char in text:
        codepoint = ord(char)
        for language_code, ranges in UNICODE_LANGUAGE_RANGES.items():
            if any(start <= codepoint <= end for start, end in ranges):
                counts[language_code] = counts.get(language_code, 0) + 1

    if counts:
        return max(counts, key=counts.get)

    return "en"


def _mymemory_code(language_code):
    return MYMEMORY_LANGUAGE_CODES.get(language_code, language_code)


def translate_text(text, target_language="en"):
    clean_text = text.strip()

    if not clean_text:
        raise ValueError("Add transcript text before translating.")

    if target_language not in SUPPORTED_TARGET_LANGUAGES:
        raise ValueError(f"Unsupported target language: {target_language}")

    if GoogleTranslator is None and MyMemoryTranslator is None:
        raise RuntimeError(
            "deep-translator is not installed. Run: pip install -r requirements.txt"
        )

    if GoogleTranslator is not None:
        try:
            return GoogleTranslator(
                source="auto",
                target=target_language,
            ).translate(clean_text)
        except Exception:
            pass

    if MyMemoryTranslator is not None:
        source_language = _detect_source_language(clean_text)

        if source_language == target_language:
            return clean_text

        try:
            return MyMemoryTranslator(
                source=_mymemory_code(source_language),
                target=_mymemory_code(target_language),
            ).translate(clean_text)
        except Exception as exc:
            raise RuntimeError(
                "Translation service failed. Check your internet connection and try again."
            ) from exc

    raise RuntimeError(
        "Translation service failed. Check your internet connection and try again."
    )


if __name__ == "__main__":
    print(translate_text("Hola equipo", "en"))
