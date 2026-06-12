from dotenv import load_dotenv
import os
import google.generativeai as genai

load_dotenv()
# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
    
model = genai.GenerativeModel("gemini-2.5-flash")


def translate_text(transcript, target_language="English"):
    """
    Translate meeting transcript into selected language.
    """

    prompt = f"""
You are an expert multilingual meeting translation assistant.

Your task is to translate the provided meeting transcript into the selected target language.

Rules:
1. Preserve the original meaning and context.
2. Maintain professional meeting terminology.
3. Do not summarize, shorten, or omit information.
4. Do not add explanations, notes, or commentary.
5. Keep names, project names, company names, email addresses, URLs, and technical terms unchanged unless a standard translation exists.
6. Return only the translated text.
7. If the selected language is English, return the original transcript corrected for grammar and punctuation while preserving meaning.
8. Maintain paragraph structure and formatting.

Supported Languages:
- English
- Hindi
- Kannada
- Telugu
- Tamil
- Malayalam

Target Language:
{target_language}

Transcript:
{transcript}

Translated Output:
"""

    response = model.generate_content(prompt)

    return response.text.strip()