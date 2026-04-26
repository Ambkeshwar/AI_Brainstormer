import streamlit as st
from core.questions import questions
from services.llm_service import generate_essay
from utils.session import init_session

st.set_page_config(page_title="AI Essay Brainstormer", layout="wide")
st.title("AI Essay Brainstormer")

init_session()

# Layout
left, right = st.columns([1, 1])

# ---------------- LEFT: CHAT ----------------
with left:
    st.subheader("Chat")

    if not st.session_state.messages:
        st.session_state.messages.append(("bot", questions[0]))

    for role, msg in st.session_state.messages:
        if role == "bot":
            st.chat_message("assistant").write(msg)
        else:
            st.chat_message("user").write(msg)

    user_input = st.chat_input("Type your answer...")

    if user_input:
        st.session_state.messages.append(("user", user_input))
        st.session_state.answers.append(user_input)
        st.session_state.step += 1

        if st.session_state.step < len(questions):
            st.session_state.messages.append(
                ("bot", questions[st.session_state.step])
            )
        else:
            with st.spinner("Generating your essay..."):
                st.session_state.essay = generate_essay(
                    st.session_state.answers
                )

            st.session_state.messages.append(("bot", "Essay generated!"))

        st.rerun()

# ---------------- RIGHT: ESSAY ----------------
with right:
    st.subheader("Your Essay")

    if st.session_state.essay:
        st.write(st.session_state.essay)
    else:
        st.info("Your essay will appear here after answering all questions.")