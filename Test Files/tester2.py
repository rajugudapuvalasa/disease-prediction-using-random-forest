import streamlit as st

# Dummy chatbot function
def chatbot_response(user_input):
    # Add your chatbot logic here
    response = "You said: " + user_input
    return response

# Streamlit app
st.title("Chatbot Integration with Streamlit")

# Sidebar for user input
user_input = st.sidebar.text_input("Talk to the chatbot:", value="Hello")

# Call the chatbot function
response = chatbot_response(user_input)

# Display chatbot response
st.sidebar.write("Chatbot says:", response)
