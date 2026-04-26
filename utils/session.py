import streamlit as st

def init_session():
    if "step" not in st.session_state:
        st.session_state.step = 0

    if "answers" not in st.session_state:
        st.session_state.answers = []

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "essay" not in st.session_state:
        st.session_state.essay = None