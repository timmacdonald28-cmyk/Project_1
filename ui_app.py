import streamlit as st
from agent import ReasoningAssistant

st.set_page_config(page_title="Reasoning Assistant", layout="wide")

if "agent" not in st.session_state:
    st.session_state.agent = ReasoningAssistant()

if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("Reasoning Assistant")
st.caption("Reasoning + tools + memory")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Ask something...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    reply = st.session_state.agent.ask(prompt)

    with st.chat_message("assistant"):
        st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})