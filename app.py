import streamlit as st

st.set_page_config(
page_title="AI Multilingual Meeting Assistant",
page_icon="🎤",
layout="wide"
)

st.title("🎤 AI Real-Time Multilingual Meeting Assistant")

st.markdown(
"""
Welcome to the AI-powered multilingual meeting assistant.

```
Features:
- Speech-to-Text
- Language Translation
- AI Meeting Summary
- Action Item Extraction
"""
```

)

st.divider()

col1, col2 = st.columns(2)

with col1:
st.subheader("Meeting Transcript")
transcript = st.text_area(
"Transcript",
height=250,
placeholder="Speech transcript will appear here..."
)

with col2:
st.subheader("Translated Text")
translated = st.text_area(
"Translation",
height=250,
placeholder="Translated text will appear here..."
)

st.divider()

col3, col4 = st.columns(2)

with col3:
st.subheader("Meeting Summary")
summary = st.text_area(
"Summary",
height=200,
placeholder="AI-generated summary will appear here..."
)

with col4:
st.subheader("Action Items")
actions = st.text_area(
"Action Items",
height=200,
placeholder="Action items will appear here..."
)

st.divider()

if st.button("Start Meeting"):
st.success("Meeting Assistant Ready")

st.sidebar.title("Settings")

target_language = st.sidebar.selectbox(
"Target Language",
["English", "Telugu", "Hindi", "Tamil", "Kannada"]
)

st.sidebar.info(
f"Selected Language: {target_language}"
)
