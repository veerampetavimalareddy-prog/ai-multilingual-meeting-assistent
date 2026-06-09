from deep_translator import GoogleTranslator


def translate_text(
    text,
    target_language="en"
):
    """
    Translate text.

    Args:
        text (str)
        target_language (str)

    Returns:
        str
    """

    try:
        translated = GoogleTranslator(
            source="auto",
            target=target_language
        ).translate(text)

        return translated

    except Exception as e:
        return f"Translation Error: {e}"


if __name__ == "__main__":

    telugu_text = "నమస్కారం"

    english = translate_text(
        telugu_text,
        "en"
    )

    print(english)