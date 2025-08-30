import os
import streamlit as st
from groq import Groq

# Initialize the Groq client with the API key
client = Groq(api_key='your_api_key')

# Function to handle chat interaction
def chat_with_bot():
    st.title("💬 Chatbot")

    # Initialize session state for storing chat messages
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Chat container
    chat_container = st.container()
    with chat_container:
        for msg in st.session_state.messages:
            with st.chat_message("user" if msg["role"] == "user" else "assistant"):
                st.write(msg["content"])

    # User input field
    st.sidebar.text_input("Talk to the chatbot:", value="Hello")
    user_input = st.chat_input("Type your message...")

    if user_input:
        # Append user message
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.write(user_input)

        try:
            # Get response from Groq API
            response = client.chat.completions.create(
                model="llama3-8b-8192",
                messages=st.session_state.messages,  # Pass chat history
                temperature=0.7,
                max_tokens=500,
                top_p=1
            )

            bot_response = response.choices[0].message.content
            st.session_state.messages.append({"role": "assistant", "content": bot_response})
            with st.chat_message("assistant"):
                st.write(bot_response)

        except Exception as e:
            st.error(f"Error: {e}")