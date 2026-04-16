import streamlit as st
from chatbot import get_response

st.set_page_config(page_title="Clinic Chatbot", layout="centered")

st.title("🏥 Agentic Clinic Chatbot")

#  Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

#  Display messages like ChatGPT
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

#  ChatGPT-style input (bottom bar)
user_input = st.chat_input("Type your message...")

if user_input:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    # Get bot response
    reply = get_response(user_input)

    # Show bot message
    st.session_state.messages.append({"role": "assistant", "content": reply})

    with st.chat_message("assistant"):
        st.markdown(reply)