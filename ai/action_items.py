import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-1.5-flash")


def extract_action_items(transcript):

    prompt = f"""
    Read the transcript and extract action items.

    Transcript:
    {transcript}

    Return a numbered list only.
    """

    response = model.generate_content(prompt)

    return response.text