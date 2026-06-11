# Contributing Guide

Thank you for contributing to AI Real-Time Multilingual Meeting Assistant.

## Setup

1. Clone the repository.
2. Create a virtual environment.
3. Activate the environment.
4. Install dependencies.

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

On Linux or macOS, activate with:

```bash
source venv/bin/activate
```

## Run Locally

```bash
streamlit run app.py
```

The app usually opens at:

```text
http://localhost:8501
```

## Branching

- Use a feature branch for new work.
- Keep `main` stable.
- Use clear commit messages, for example `Fix recorded audio transcription`.

## Before Committing

Run a quick compile check:

```bash
python -m py_compile app.py speech/*.py translation/*.py ai/*.py database/*.py
```

Manually verify the app starts:

```bash
streamlit run app.py
```

Recommended feature checks:

- Add text in the transcript box.
- Detect language.
- Translate the transcript.
- Generate summary and action items.
- Record short browser audio and transcribe it.
- Upload a WAV file and transcribe it.

## Environment Variables

Optional:

```text
GEMINI_API_KEY=your_api_key
WHISPER_MODEL_NAME=tiny
```

If `GEMINI_API_KEY` is not set, the app uses local fallback summary and action item extraction.

## Pull Request Checklist

- The app runs locally.
- User-facing errors are clear.
- Dependencies are added to `requirements.txt`.
- Temporary files, local databases, cache files, and `__pycache__` files are not committed.
- Documentation is updated when user behavior changes.

