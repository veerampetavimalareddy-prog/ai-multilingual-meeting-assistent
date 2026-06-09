import sounddevice as sd
from scipy.io.wavfile import write


def record_audio(
    filename="audio.wav",
    duration=10,
    sample_rate=44100
):
    """
    Records audio from microphone and saves it.

    Args:
        filename (str): Output audio filename
        duration (int): Recording duration in seconds
        sample_rate (int): Sample rate

    Returns:
        str: Path to saved audio file
    """

    print("Recording started...")

    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="int16"
    )

    sd.wait()

    write(filename, sample_rate, recording)

    print("Recording finished.")

    return filename


if __name__ == "__main__":
    path = record_audio()
    print(f"Saved: {path}")