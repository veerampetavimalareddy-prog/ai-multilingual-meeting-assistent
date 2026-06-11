# Agents Guide

This file gives coding agents and maintainers the project context needed to work safely in this repository.

## Project Overview

AI Real-Time Multilingual Meeting Assistant is a Streamlit app for multilingual meeting workflows. It can accept typed transcripts, uploaded audio, or browser-recorded audio, then detect language, translate transcript text, generate meeting summaries, extract action items, and save meeting history in SQLite.

## Important Entry Points

- `app.py`: Main Streamlit application and UI flow.
- `speech/transcriber.py`: Whisper transcription logic.
- `speech/recorder.py`: Local-machine microphone recording fallback.
- `speech/language_detector.py`: Transcript language detection.
- `translation/translator.py`: Transcript translation.
- `ai/summarizer.py`: Meeting summary generation.
- `ai/action_items.py`: Action item extraction.
- `ai/local_notes.py`: Offline fallback notes generation.
- `database/db.py`: SQLite persistence.

## Runtime Notes

- Install dependencies with `pip install -r requirements.txt`.
- Run the app with `streamlit run app.py`.
- Browser recording uses Streamlit `st.audio_input`.
- WAV recordings are decoded directly in Python before being sent to Whisper.
- Non-WAV uploads such as MP3, M4A, OGG, and FLAC may require `ffmpeg`.
- Whisper defaults to the `tiny` model for faster local transcription. Set `WHISPER_MODEL_NAME` to use another model.
- Gemini is optional. If `GEMINI_API_KEY` is unavailable or Gemini fails, local fallback summary/action extraction is used.

## Development Guidelines

- Keep changes focused on the requested feature or bug.
- Preserve the simple module layout; avoid introducing new frameworks unless necessary.
- Prefer clear user-facing errors in Streamlit over silent failures.
- Do not commit generated files such as `__pycache__`, local database snapshots, or temporary audio files.
- Test text flows with direct Python smoke tests where possible.
- Test the app with `streamlit run app.py` before handing off UI changes.

## Useful Checks

```bash
python -m py_compile app.py speech/*.py translation/*.py ai/*.py database/*.py
python -c "from translation.translator import translate_text; print(translate_text('Hola equipo', 'en'))"
python -c "from speech.language_detector import detect_language; print(detect_language('Hello team'))"
```

