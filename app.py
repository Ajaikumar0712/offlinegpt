import streamlit as st
from datetime import datetime
import requests
import json
from collollama import callOLLAMA


st.set_page_config(
    page_title="ChatGPT API Demo"
    )

if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append({
            "role": "assistant",
            "content": "Hi, im your chatbot assistant. how can i help you today?"

        }
      )

if "is_typing" not in st.session_state:
    st.session_state.is_typing = False


st.title("ChatGPT API ")
st.markdown(" This is a simple demo of the ChatGPT API ")

st.subheader("Chat Here")


for message in st.session_state.messages:
    if message["role"] == "user":
        st.info(message['content'])
    else:
        st.success(message['content'])

if st.session_state.is_typing:
    st.markdown("**Assistant is typing...**")
    st.warning("Please wait...")

st.markdown("---")
st.subheader(" your message")

with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_input("Type your message here", key="user_input")
    submit_button = st.form_submit_button("Send")       

col1, col2 = st.columns([1, 1])

with col1:
     clear_button = st.button("Clear Chat")

if submit_button and user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input.strip()
    })
    st.session_state.is_typing = True
    st.rerun()

if st.session_state.is_typing:
    user_message = st.session_state.messages[-1]["content"]
    bot_response = callOLLAMA(user_message)   
    st.session_state.messages.append({
        "role": "assistant",
        "content": bot_response
    })
    st.session_state.is_typing = False
    st.rerun()