# User Manual

## About The App

AI Real-Time Multilingual Meeting Assistant helps users work with multilingual meetings. You can enter or capture a transcript, detect the language, translate it, generate a meeting summary, extract action items, and save meeting history.

## Start The App

Install dependencies:

```bash
pip install -r requirements.txt
```

Run Streamlit:

```bash
streamlit run app.py
```

Open the local URL shown in the terminal, usually:

```text
http://localhost:8501
```

## Choose Translation Language

Use the sidebar to choose the target language. Supported target languages are:

- English
- Telugu
- Hindi
- Tamil
- Kannada
- Malayalam

## Add A Transcript

Use one of the Transcript tabs:

- Text: Paste or type meeting transcript text.
- Audio upload: Upload an audio file and click `Transcribe uploaded audio`.
- Record: Record audio in the browser and click `Transcribe recording`.

For best recording results:

- Allow microphone permission in the browser.
- Speak clearly.
- Keep recordings short while testing.
- Use WAV audio when uploading files.

## Detect Language

After adding transcript text, click `Detect language`. The detected language appears in the disabled text field.

## Translate Transcript

After adding transcript text, choose a target language in the sidebar and click `Translate transcript`. The translated text appears in the translation box.

Translation uses online translation providers, so it requires an internet connection.

## Generate Meeting Notes

After adding transcript text, click `Generate summary and action items`.

The app creates:

- A meeting summary.
- A numbered action item list.

If Gemini is configured with `GEMINI_API_KEY`, Gemini is used. If Gemini is unavailable, the app uses local fallback note generation.

## Meeting History

Generated meeting notes are saved in the local SQLite database file `meetings.db`. Saved meetings appear in the Meeting History section.

## Troubleshooting

If recording does not start:

- Check browser microphone permission.
- Try refreshing the page.
- Try the Audio upload tab with a WAV file.

If transcription is slow:

- The first run may load the Whisper model.
- Keep test recordings short.
- Use `WHISPER_MODEL_NAME=tiny` for faster local transcription.

If translation fails:

- Check internet access.
- Try again after a few seconds.
- Use shorter transcript text while testing.

If summaries or action items fail:

- Check `GEMINI_API_KEY` if you expect Gemini output.
- The app can still generate local fallback notes without Gemini.

