import streamlit as st
from utils.i18n import get_text


def render_language_tools(ui_language):
    st.subheader(get_text("language_tools", ui_language))
