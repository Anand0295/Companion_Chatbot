# Companion Chatbot - Conversational Assistant

## About Project

Companion Chatbot provides a clean Streamlit chat interface converted from a desktop Tkinter GUI, maintaining conversational history across turns.

It supports an optional OpenAI API key (`gpt-4o-mini`) for full generative responses and falls back gracefully to built-in intent-based replies when no API key is provided.

## Key Features

- **chat_history:** Session-scoped list of user and assistant turns.
- **api_key:** Optional OpenAI key for live LLM completions.
- **fallback_intents:** Built-in rule-based intent handlers for zero-config operation.

## Potential Applications

- Lightweight conversational assistant for interactive demos and prototyping.
- Template for hybrid rule-based + LLM chat interfaces in Streamlit.

## Learning Objectives

- Build multi-turn chat interfaces using `st.chat_message` and `st.chat_input`.
- Implement graceful API-key fallback patterns for cloud-hosted demos.

## Project Characteristics

- **Interface:** Streamlit Chat UI (`st.chat_message`, `st.chat_input`)
- **Backend:** Python `requests` OpenAI integration + local intent engine
- **Domain:** Conversational AI and Chatbots

This project is structured for reproducible exploration and clean deployment on Streamlit Community Cloud.

## Live App

[https://anand0295-companion-chatbot-app-bth4zf.streamlit.app/](https://anand0295-companion-chatbot-app-bth4zf.streamlit.app/)
