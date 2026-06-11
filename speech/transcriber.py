from pathlib import Path
import os
import wave

import numpy as np
from scipy import signal
import whisper


MODEL_NAME = os.getenv("WHISPER_MODEL_NAME", "tiny")
WHISPER_SAMPLE_RATE = 16000
model = None


def get_model():
    global model

    if model is None:
        model = whisper.load_model(MODEL_NAME)

    return model


def load_wav_audio(audio_path):
    with wave.open(str(audio_path), "rb") as audio_file:
        channels = audio_file.getnchannels()
        sample_width = audio_file.getsampwidth()
        sample_rate = audio_file.getframerate()
        frames = audio_file.readframes(audio_file.getnframes())

    if sample_width == 1:
        audio = np.frombuffer(frames, dtype=np.uint8).astype(np.float32)
        audio = (audio - 128.0) / 128.0
    elif sample_width == 2:
        audio = np.frombuffer(frames, dtype=np.int16).astype(np.float32)
        audio = audio / 32768.0
    elif sample_width == 4:
        audio = np.frombuffer(frames, dtype=np.int32).astype(np.float32)
        audio = audio / 2147483648.0
    else:
        raise ValueError(f"Unsupported WAV sample width: {sample_width} bytes")

    if channels > 1:
        audio = audio.reshape(-1, channels).mean(axis=1)

    if sample_rate != WHISPER_SAMPLE_RATE:
        greatest_common_divisor = np.gcd(sample_rate, WHISPER_SAMPLE_RATE)
        audio = signal.resample_poly(
            audio,
            WHISPER_SAMPLE_RATE // greatest_common_divisor,
            sample_rate // greatest_common_divisor,
        ).astype(np.float32)

    return audio


def transcribe_audio(audio_path):
    """
    Convert speech to text.

    Args:
        audio_path (str)

    Returns:
        str
    """

    audio_file = Path(audio_path)

    if audio_file.suffix.lower() == ".wav":
        audio = load_wav_audio(audio_file)
    else:
        audio = str(audio_file)

    try:
        result = get_model().transcribe(audio)
    except FileNotFoundError as exc:
        raise RuntimeError(
            "Whisper could not decode this audio file. WAV recordings work without extra tools; "
            "MP3, M4A, OGG, and FLAC uploads require ffmpeg to be installed."
        ) from exc

    return result["text"]


if __name__ == "__main__":
    transcript = transcribe_audio("audio.wav")
    print(transcript)
