import os

try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None

try:
    import google.generativeai as genai
except ImportError:
    genai = None

from ai.local_notes import extract_local_action_items

if load_dotenv is not None:
    load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


def get_model():
    if genai is None or not GEMINI_API_KEY:
        return None

    genai.configure(api_key=GEMINI_API_KEY)
    return genai.GenerativeModel("gemini-1.5-flash")


def extract_action_items(transcript):
    clean_transcript = transcript.strip()

    if not clean_transcript:
        raise ValueError("Add transcript text before extracting action items.")

    prompt = f"""
    Read the transcript and extract action items.

    Transcript:
    {clean_transcript}

    Return a numbered list only.
    """

    model = get_model()

    if model is None:
        return extract_local_action_items(clean_transcript)

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception:
        return extract_local_action_items(clean_transcript)
