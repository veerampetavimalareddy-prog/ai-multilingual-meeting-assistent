import os

try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None

try:
    import google.generativeai as genai
except ImportError:
    genai = None

from ai.local_notes import generate_local_summary

if load_dotenv is not None:
    load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


def get_model():
    if genai is None or not GEMINI_API_KEY:
        return None

    genai.configure(api_key=GEMINI_API_KEY)
    return genai.GenerativeModel("gemini-1.5-flash")


def generate_summary(transcript):
    clean_transcript = transcript.strip()

    if not clean_transcript:
        raise ValueError("Add transcript text before generating a summary.")

    prompt = f"""
    Summarize the following meeting transcript.

    Transcript:
    {clean_transcript}

    Provide:
    - Key discussion points
    - Important decisions
    - Updates
    """

    model = get_model()

    if model is None:
        return generate_local_summary(clean_transcript)

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception:
        return generate_local_summary(clean_transcript)
