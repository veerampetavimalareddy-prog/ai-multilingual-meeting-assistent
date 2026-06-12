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
from utils.i18n import get_text

if load_dotenv is not None:
    load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


def get_model():
    if genai is None or not GEMINI_API_KEY:
        return None

    genai.configure(api_key=GEMINI_API_KEY)
    return genai.GenerativeModel("gemini-1.5-flash")


def extract_action_items(transcript, language_code="en"):
    clean_transcript = transcript.strip()

    if not clean_transcript:
        raise ValueError(get_text("empty_action_items_error", language_code))

    prompt = f"""
    {get_text("action_items_prompt_header", language_code)}

    Transcript:
    {clean_transcript}

    {get_text("action_items_prompt_body", language_code)}
    """

    model = get_model()

    if model is None:
        return extract_local_action_items(clean_transcript)

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception:
        return extract_local_action_items(clean_transcript)
