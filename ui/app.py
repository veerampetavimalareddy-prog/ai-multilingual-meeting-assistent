import streamlit as st

from ai.summarizer import generate_summary
from ai.action_items import extract_action_items

from database.db import (
    create_database,
    save_meeting,
    get_meetings
)

create_database()

st.title("AI Multilingual Meeting Assistant")

transcript = st.text_area(
    "Meeting Transcript",
    height=250
)

if st.button("Generate Meeting Notes"):

    summary = generate_summary(transcript, "en")

    actions = extract_action_items(transcript, "en")

    save_meeting(
        transcript,
        summary,
        actions
    )

    st.subheader("Summary")
    st.write(summary)

    st.subheader("Action Items")
    st.write(actions)

st.divider()

st.subheader("Meeting History")

meetings = get_meetings()

for meeting in meetings:

    st.write("Meeting ID:", meeting[0])

    st.write("Transcript:")
    st.write(meeting[1])

    st.write("Summary:")
    st.write(meeting[2])

    st.write("Action Items:")
    st.write(meeting[3])

    st.divider()
