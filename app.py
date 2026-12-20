"""Companion Chatbot - Streamlit Application."""

from __future__ import annotations

from datetime import datetime, timezone

import streamlit as st

st.set_page_config(page_title="Companion Chatbot", layout="wide")


def generate_reply(text: str) -> str:
    lower = text.strip().lower()
    if any(g in lower for g in ["hello", "hi", "hey"]):
        return "Hello! How can I support you today?"
    if "time" in lower:
        return f"Current UTC time is {datetime.now(timezone.utc).strftime('%H:%M on %A, %d %b %Y')}."
    if "name" in lower:
        return "I am Companion, your conversational assistant."
    if "remember" in lower:
        return "Noted. I have saved that in our session memory."
    if "help" in lower:
        return "I can chat, keep session context, and answer simple prompts."
    if lower.endswith("?"):
        return "That is an interesting question. What outcome are you aiming for?"
    return f"I hear you: '{text.strip()}'. Tell me more about what you have in mind."


if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        {"role": "assistant", "content": "Hello. I am Companion. Ask me anything or share what is on your mind."}
    ]

with st.sidebar:
    st.header("Companion Chatbot")
    st.metric("Messages in Memory", len(st.session_state.chat_history))
    if st.button("Clear Conversation", use_container_width=True):
        st.session_state.chat_history = [
            {"role": "assistant", "content": "Session cleared. How can I help you today?"}
        ]
        st.rerun()

st.title("Companion Chatbot")

for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

prompt = st.chat_input("Type your message...")
if prompt:
    st.session_state.chat_history.append({"role": "user", "content": prompt})
    reply = generate_reply(prompt)
    st.session_state.chat_history.append({"role": "assistant", "content": reply})
    st.rerun()
