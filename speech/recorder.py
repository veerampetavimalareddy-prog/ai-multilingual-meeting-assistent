import tempfile

import sounddevice as sd
from scipy.io.wavfile import write


def record_audio(filename=None, duration=10, sample_rate=44100):
    """
    Records audio from microphone and saves it.

    Args:
        filename (str): Output audio filename
        duration (int): Recording duration in seconds
        sample_rate (int): Sample rate

    Returns:
        str: Path to saved audio file
    """

    if filename is None:
        audio_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
        filename = audio_file.name
        audio_file.close()

    try:
        devices = sd.query_devices()
        if not any(device.get("max_input_channels", 0) > 0 for device in devices):
            raise RuntimeError("No input microphone was found.")

        recording = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="int16",
        )
        sd.wait()
        write(filename, sample_rate, recording)
    except Exception as exc:
        raise RuntimeError(
            "Local microphone recording failed. Use the browser recorder or audio upload instead."
        ) from exc

    return filename


if __name__ == "__main__":
    path = record_audio()
    print(f"Saved: {path}")
