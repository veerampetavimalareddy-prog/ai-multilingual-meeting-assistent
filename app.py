from pathlib import Path
import tempfile

import streamlit as st
from utils.i18n import get_text
from utils.ui import render_language_tools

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
}

DEFAULT_UI_LANGUAGE = "en"


def initialize_state():
    if "transcript" not in st.session_state:
        st.session_state.transcript = ""

    if "detected_language" not in st.session_state:
        st.session_state.detected_language = ""

    if "translated_text" not in st.session_state:
        st.session_state.translated_text = ""

    if "summary" not in st.session_state:
        st.session_state.summary = ""

    if "action_items" not in st.session_state:
        st.session_state.action_items = ""

    if "ui_language" not in st.session_state:
        st.session_state.ui_language = DEFAULT_UI_LANGUAGE

    defaults = {
        "transcript": "",
        "translated_text": "",
        "detected_language": "",
        "summary": "",
        "action_items": "",
        "ui_language": DEFAULT_UI_LANGUAGE,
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
    current_ui_language = st.session_state.get("ui_language", DEFAULT_UI_LANGUAGE)

    st.sidebar.subheader(get_text("ui_language", current_ui_language))

    ui_language_choice = st.sidebar.selectbox(
        get_text("select_ui_language", current_ui_language),
        ["English", "Telugu", "Hindi"],
        index=["English", "Telugu", "Hindi"].index(
            next(
                (
                    name
                    for name, code in LANGUAGE_OPTIONS.items()
                    if code == current_ui_language
                ),
                "English",
            )
        ),
        key="language_selector",
    )

    language_map = {
        "English": "en",
        "Telugu": "te",
        "Hindi": "hi",
    }

    st.session_state.ui_language = language_map[ui_language_choice]

    st.sidebar.title(get_text("sidebar_title", st.session_state.ui_language))

    return ui_language_choice, language_map[ui_language_choice]


def render_transcript_input(ui_language):
    st.subheader(get_text("transcript", ui_language))
    input_tab, upload_tab, record_tab = st.tabs(
        [
            get_text("text_tab", ui_language),
            get_text("upload_audio", ui_language),
            get_text("record_audio", ui_language),
        ]
    )

    # ---------------- TEXT TAB ----------------
    with input_tab:
        st.session_state.transcript = st.text_area(
            get_text("transcript", ui_language),
            value=st.session_state.transcript,
            height=260,
            placeholder=get_text("paste_transcript_here", ui_language),
        )

    # ---------------- UPLOAD TAB ----------------
    with upload_tab:
        uploaded_file = st.file_uploader(
            get_text("upload_audio", ui_language),
            type=["wav", "mp3", "m4a", "ogg", "flac"],
        )

        if st.button(
            get_text("transcribe_uploaded_audio", ui_language),
            disabled=uploaded_file is None,
        ):
            try:
                transcribe_audio = get_transcriber()
                audio_path = save_uploaded_audio(uploaded_file)

                with st.spinner(get_text("transcribing", ui_language)):
                    st.session_state.transcript = transcribe_audio(audio_path).strip()

                st.success(get_text("done", ui_language))

            except Exception as exc:
                st.error(str(exc))

    # ---------------- RECORD TAB ----------------
    with record_tab:
        recorded_audio = None

        if hasattr(st, "audio_input"):
            recorded_audio = st.audio_input(get_text("record_audio", ui_language))
        else:
            st.info(get_text("upgrade_streamlit_for_recording", ui_language))

        if st.button(
            get_text("transcribe_recording", ui_language),
            disabled=recorded_audio is None,
        ):
            try:
                transcribe_audio = get_transcriber()
                audio_path = save_uploaded_audio(recorded_audio)

                with st.spinner(get_text("transcribing", ui_language)):
                    st.session_state.transcript = transcribe_audio(audio_path).strip()

                st.success(get_text("done", ui_language))

            except Exception as exc:
                st.error(str(exc))

    # ---------------- LOCAL RECORD ----------------
    st.divider()

    duration = st.slider(
        get_text("local_recording_duration", ui_language), 5, 60, 10, 5
    )

    if st.button(get_text("record_locally_and_transcribe", ui_language)):
        try:
            record_audio = get_recorder()
            transcribe_audio = get_transcriber()

            with st.spinner(get_text("recording", ui_language)):
                audio_path = record_audio(duration=duration)

            with st.spinner(get_text("transcribing", ui_language)):
                st.session_state.transcript = transcribe_audio(audio_path).strip()

            st.success(get_text("done", ui_language))

        except Exception as exc:
            st.error(str(exc))


def render_meeting_notes(save_meeting, ui_language):
    st.subheader(get_text("summary", ui_language))

    if st.button(
        get_text("generate_summary_action_items", ui_language), type="primary"
    ):
        if not st.session_state.transcript.strip():
            st.error(get_text("add_transcript_first", ui_language))
        else:
            try:
                generate_summary, extract_action_items = get_ai_functions()
                with st.spinner(get_text("generating_meeting_notes", ui_language)):
                    st.session_state.summary = generate_summary(
                        st.session_state.transcript, ui_language
                    )
                    st.session_state.action_items = extract_action_items(
                        st.session_state.transcript, ui_language
                    )

                if save_meeting is not None:
                    save_meeting(
                        st.session_state.transcript,
                        st.session_state.summary,
                        st.session_state.action_items,
                    )
                st.success(get_text("meeting_notes_generated_saved", ui_language))
            except Exception as exc:
                st.error(get_text("could_not_generate_meeting_notes", ui_language))
                st.caption(str(exc))

    summary_col, actions_col = st.columns(2)

    with summary_col:
        st.text_area(
            get_text("summary_label", ui_language),
            value=st.session_state.summary,
            height=220,
            disabled=True,
        )

    with actions_col:
        st.text_area(
            get_text("action_items_label", ui_language),
            value=st.session_state.action_items,
            height=220,
            disabled=True,
        )


def render_history(get_meetings, ui_language):
    if get_meetings is None:
        return

    st.subheader(get_text("history", ui_language))

    try:
        meetings = get_meetings()
    except Exception as exc:
        st.error(get_text("could_not_load_meeting_history", ui_language))
        st.caption(str(exc))
        return

    if not meetings:
        st.info(get_text("no_saved_meetings_yet", ui_language))
        return

    for meeting_id, transcript, summary, action_items in reversed(meetings):
        with st.expander(f"{get_text('meeting_label', ui_language)} {meeting_id}"):
            st.write(get_text("transcript_label", ui_language))
            st.write(transcript)
            st.write(get_text("summary_label", ui_language))
            st.write(summary)
            st.write(get_text("action_items_label", ui_language))
            st.write(action_items)


def main():
    initialize_state()

    st.set_page_config(
        page_title="ai-multilingual-meeting-assistant",
        page_icon="AI",
        layout="wide",
    )

    render_sidebar()
    ui_language = st.session_state.get("ui_language", DEFAULT_UI_LANGUAGE)
    get_meetings, save_meeting = load_database()

    st.title(get_text("app_title", ui_language))

    st.markdown(f"""
### {get_text('about_heading', ui_language)}

{get_text('about_text', ui_language)}

### {get_text('features_heading', ui_language)}

- {get_text('feature_speech_to_text', ui_language)}
- {get_text('feature_language_detection', ui_language)}
- {get_text('feature_translation_support', ui_language)}
- {get_text('feature_ai_summaries', ui_language)}
- {get_text('feature_action_items', ui_language)}
- {get_text('feature_history_storage', ui_language)}

### {get_text('supported_heading', ui_language)}

- {get_text('supported_english', ui_language)}
- {get_text('supported_hindi', ui_language)}
- {get_text('supported_telugu', ui_language)}
### {get_text('how_heading', ui_language)}

1. {get_text('step_1', ui_language)}
2. {get_text('step_2', ui_language)}
3. {get_text('step_3', ui_language)}
4. {get_text('step_4', ui_language)}
5. {get_text('step_5', ui_language)}
6. {get_text('step_6', ui_language)}
7. {get_text('step_7', ui_language)}
""")

    render_transcript_input(ui_language)
    st.divider()
    render_language_tools(ui_language)
    st.divider()
    render_meeting_notes(save_meeting, ui_language)
    st.divider()
    render_history(get_meetings, ui_language)

    st.divider()

    st.markdown(f"""
---
### {get_text('footer_heading', ui_language)}

{get_text('built_using', ui_language)}

- Streamlit
- Whisper
- Gemini AI
- SQLite
- Python

{get_text('supports', ui_language)}
- {get_text('supported_english', ui_language)}
- {get_text('supported_hindi', ui_language)}
- {get_text('supported_telugu', ui_language)}
""")


if __name__ == "__main__":
    main()
