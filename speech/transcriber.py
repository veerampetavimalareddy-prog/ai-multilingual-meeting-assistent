import whisper


MODEL_NAME = "base"
model = None


def get_model():
    global model

    if model is None:
        model = whisper.load_model(MODEL_NAME)

    return model


def transcribe_audio(audio_path):
    """
    Convert speech to text.

    Args:
        audio_path (str)

    Returns:
        str
    """

    result = get_model().transcribe(audio_path)

    return result["text"]


if __name__ == "__main__":
    transcript = transcribe_audio("audio.wav")
    print(transcript)
