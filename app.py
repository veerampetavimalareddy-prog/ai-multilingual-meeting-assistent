from pathlib import Path
import tempfile

import streamlit as st
if "transcript" not in st.session_state:
    st.session_state.transcript = ""

if "translated_text" not in st.session_state:
    st.session_state.translated_text = ""

if "summary" not in st.session_state:
    st.session_state.summary = ""

if "action_items" not in st.session_state:
    st.session_state.action_items = []

LANGUAGE_OPTIONS = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
}


def initialize_state():
    defaults = {
        "transcript": "",
        "translated_text": "",
        "detected_language": "",
        "summary": "",
        "action_items": "",
    }

    for key, value in defaults.items():
        st.session_state.setdefault(key, value)


@st.cache_resource(show_spinner=False)
def get_database_functions():
    from database.db import create_database, get_meetings, save_meeting

    create_database()
    return get_meetings, save_meeting


@st.cache_resource(show_spinner=False)
def get_transcriber():
    from speech.transcriber import transcribe_audio

    return transcribe_audio


@st.cache_resource(show_spinner=False)
def get_recorder():
    from speech.recorder import record_audio

    return record_audio


@st.cache_resource(show_spinner=False)
def get_language_detector():
    from speech.language_detector import detect_language

    return detect_language


@st.cache_resource(show_spinner=False)
def get_translator():
    from translation.translator import translate_text

    return translate_text


@st.cache_resource(show_spinner=False)
def get_ai_functions():
    from ai.action_items import extract_action_items
    from ai.summarizer import generate_summary

    return generate_summary, extract_action_items


def load_database():
    try:
        return get_database_functions()
    except Exception as exc:
        st.sidebar.error("Database unavailable")
        st.sidebar.caption(str(exc))
        return None, None


def save_uploaded_audio(uploaded_file):
    suffix = Path(uploaded_file.name).suffix or ".wav"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as audio_file:
        audio_file.write(uploaded_file.getbuffer())
        return audio_file.name


def render_sidebar():
    st.sidebar.title("⚙️ Settings")

    st.sidebar.markdown("""
### Translation Settings

Choose the language for transcript translation.

Supported Languages:

- English (Default)
- Hindi
- Telugu
- Tamil
- Kannada
- Malayalam
""")

    target_name = st.sidebar.selectbox(
        "Target Language",
        list(LANGUAGE_OPTIONS),
        index=0
    )

    st.sidebar.divider()

    st.sidebar.info(
        f"Selected Language: {target_name}"
    )

    st.sidebar.caption(
        "AI Real-Time Multilingual Meeting Assistant"
    )

    return target_name, LANGUAGE_OPTIONS[target_name]

def render_transcript_input():
    st.subheader("Transcript")

    input_tab, upload_tab, record_tab = st.tabs(["Text", "Audio upload", "Record"])

    with input_tab:
        st.session_state.transcript = st.text_area(
            "Meeting transcript",
            value=st.session_state.transcript,
            height=260,
            placeholder="Paste the meeting transcript here, or use the audio tabs.",
        )

    with upload_tab:
        uploaded_file = st.file_uploader(
            "Upload meeting audio",
            type=["wav", "mp3", "m4a", "ogg", "flac"],
        )

        if st.button("Transcribe uploaded audio", disabled=uploaded_file is None):
            try:
                transcribe_audio = get_transcriber()
                audio_path = save_uploaded_audio(uploaded_file)
                with st.spinner("Transcribing audio with Whisper..."):
                    st.session_state.transcript = transcribe_audio(audio_path).strip()
                st.success("Audio transcribed.")
            except Exception as exc:
                st.error("Could not transcribe uploaded audio.")
                st.caption(str(exc))

    with record_tab:
        recorded_audio = None

        if hasattr(st, "audio_input"):
            recorded_audio = st.audio_input("Record meeting audio")
        else:
            st.info(
                "Your Streamlit version does not include browser microphone recording. "
                "Use audio upload, or upgrade Streamlit."
            )

        if st.button("Transcribe recording", disabled=recorded_audio is None):
            try:
                transcribe_audio = get_transcriber()
                audio_path = save_uploaded_audio(recorded_audio)
                with st.spinner("Transcribing recording..."):
                    st.session_state.transcript = transcribe_audio(audio_path).strip()
                st.success("Recording transcribed.")
            except Exception as exc:
                st.error("Could not transcribe recording.")
                st.caption(str(exc))

        st.divider()
        duration = st.slider("Local recording duration", min_value=5, max_value=60, value=10, step=5)
        st.caption("Local recording uses the microphone attached to the Python process.")

        if st.button("Record locally and transcribe"):
            try:
                record_audio = get_recorder()
                transcribe_audio = get_transcriber()
                with st.spinner("Recording audio..."):
                    audio_path = record_audio(duration=duration)
                with st.spinner("Transcribing recording..."):
                    st.session_state.transcript = transcribe_audio(audio_path).strip()
                st.success("Recording transcribed.")
            except Exception as exc:
                st.error("Could not record or transcribe audio.")
                st.caption(str(exc))


def render_language_tools(
    target_language_name,
    target_language_code
):
    st.subheader("🌍 Language Detection & Translation")

    st.info(
    """
    Detect the language of the transcript and translate it into the selected language.

    Supported:
    English, Hindi, Telugu, Tamil, Kannada, Malayalam
    """
    )
    detect_col, translate_col = st.columns(2)
    with detect_col:
        if st.button("Detect language"):
            if not st.session_state.get("transcript", "").strip():
                st.error("Add a transcript first.")
            else:
                try:
                    detect_language = get_language_detector()
                    st.session_state.detected_language = detect_language(st.session_state.transcript)
                except Exception as exc:
                    st.error("Language detection failed.")
                    st.caption(str(exc))

        st.text_input(
            "Detected language",
            value=st.session_state.detected_language,
            disabled=True,
        )

    with translate_col:
        if st.button("Translate transcript"):
            if not st.session_state.get("transcript", "").strip():
                st.error("Add a transcript first.")
            else:
                try:
                    translate_text = get_translator()
                    with st.spinner("Translating transcript..."):
                        st.session_state.translated_text = translate_text(
    transcript=st.session_state.transcript,
    target_language=target_language_name
)
                except Exception as exc:
                    st.error("Translation failed.")
                    st.caption(str(exc))

        st.text_area(
            "Translated text",
            value=st.session_state.translated_text,
            height=170,
            disabled=True,
        )


def render_meeting_notes(save_meeting):
    st.subheader("Meeting Notes")

    if st.button("Generate summary and action items", type="primary"):
        if not st.session_state.transcript.strip():
            st.error("Add a transcript first.")
        else:
            try:
                generate_summary, extract_action_items = get_ai_functions()
                with st.spinner("Generating meeting notes with Gemini..."):
                    st.session_state.summary = generate_summary(st.session_state.transcript)
                    st.session_state.action_items = extract_action_items(st.session_state.transcript)

                if save_meeting is not None:
                    save_meeting(
                        st.session_state.transcript,
                        st.session_state.summary,
                        st.session_state.action_items,
                    )
                st.success("Meeting notes generated and saved.")
            except Exception as exc:
                st.error("Could not generate meeting notes.")
                st.caption(str(exc))

    summary_col, actions_col = st.columns(2)

    with summary_col:
        st.text_area(
            "Summary",
            value=st.session_state.summary,
            height=220,
            disabled=True,
        )

    with actions_col:
        st.text_area(
            "Action items",
            value=st.session_state.action_items,
            height=220,
            disabled=True,
        )


def render_history(get_meetings):
    if get_meetings is None:
        return

    st.subheader("Meeting History")

    try:
        meetings = get_meetings()
    except Exception as exc:
        st.error("Could not load meeting history.")
        st.caption(str(exc))
        return

    if not meetings:
        st.info("No saved meetings yet.")
        return

    for meeting_id, transcript, summary, action_items in reversed(meetings):
        with st.expander(f"Meeting {meeting_id}"):
            st.write("Transcript")
            st.write(transcript)
            st.write("Summary")
            st.write(summary)
            st.write("Action Items")
            st.write(action_items)


def main():
    st.set_page_config(
        page_title="AI Multilingual Meeting Assistant",
        page_icon="AI",
        layout="wide",
    )

    initialize_state()
    target_language_name, target_language_code = render_sidebar()
    get_meetings, save_meeting = load_database()

    st.title("🎤 AI Real-Time Multilingual Meeting Assistant")

    st.markdown("""
    ### About the Application

    AI Real-Time Multilingual Meeting Assistant helps participants communicate across language barriers during meetings.

    ### Features

    - 🎙️ Speech-to-Text using Whisper
    - 🌍 Automatic Language Detection
    - 🔄 Translation Support
    - 📝 AI Meeting Summaries
    - ✅ Action Item Extraction
    - 💾 Meeting History Storage

    ### Supported Languages

    - English (Default)
    - Hindi
    - Telugu
    - Tamil
    - Kannada
    - Malayalam

    ### How It Works

    1. Upload or record meeting audio
    2. Convert speech into text
    3. Detect the spoken language
    4. Translate into the selected language
    5. Generate meeting summaries
    6. Extract action items
    7. Save meeting history
    """)

    #st.success(
      #  f"Current Translation Target Language: {target_language_name}"
    # )

    render_transcript_input()
    st.divider()
    render_language_tools(
        target_language_name,
        target_language_code
    )
    st.divider()
    render_meeting_notes(save_meeting)
    st.divider()
    render_history(get_meetings)


    st.divider()

    st.markdown("""
---
### AI Real-Time Multilingual Meeting Assistant

Built using:

- Streamlit
- Whisper
- Gemini AI
- SQLite
- Python

Supports:
English, Hindi, Telugu, Tamil, Kannada, Malayalam
""")

if __name__ == "__main__":
    main()
