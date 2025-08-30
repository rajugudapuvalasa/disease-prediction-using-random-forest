import streamlit as st
import pandas as pd
import os
def feedbackform():
# Set page configuration
    

    # Header with animation
    st.title("🌟 Feedback System - Disease Prediction")


    # Increase font size for the subheader and description using Markdown
    # Check if the feedback CSV exists; create it if it doesn't
    if not os.path.isfile("feedback.csv"):
        feedback_df = pd.DataFrame(columns=["Name", "Email", "Rating", "Comments"])
        feedback_df.to_csv("feedback.csv", index=False)

    # Center the feedback form using a columns layout
    
    st.markdown("<h3 style='font-size: 32px;'>Feedback Form</h3>", unsafe_allow_html=True)

        # Set session state to store form data
    if 'name' not in st.session_state:
            st.session_state.name = ""
    if 'email' not in st.session_state:
            st.session_state.email = ""
    if 'rating' not in st.session_state:
            st.session_state.rating = 3
    if 'comments' not in st.session_state:
            st.session_state.comments = ""

        # Feedback form inputs
    st.markdown("<h4 style='font-size: 30px; font-weight: bold;'>Your Name</h4>", unsafe_allow_html=True)
    name = st.text_input("", value=st.session_state.name, key="name_input")

    st.markdown("<h4 style='font-size: 30px; font-weight: bold;'>Your Email</h4>", unsafe_allow_html=True)
    email = st.text_input("", value=st.session_state.email, key="email_input")

    st.markdown("<h4 style='font-size: 30px; font-weight: bold;'>Rate the System (1: Poor, 5: Excellent)</h4>", unsafe_allow_html=True)
    rating = st.slider("", 1, 5, st.session_state.rating, key="rating_slider")

    st.markdown("<h4 style='font-size: 30px; font-weight: bold;'>Additional Comments</h4>", unsafe_allow_html=True)
    comments = st.text_area("", value=st.session_state.comments, key="comments_area")

        # Submit feedback and write to CSV file
    if st.button("Submit Feedback"):
            if not name.strip():
                st.error("Please enter your name.")
            elif not email.strip():
                st.error("Please enter your email.")
            elif not comments.strip():
                st.error("Please enter your comments.")
            else:
                feedback_data = {"Name": [name], "Email": [email], "Rating": [rating], "Comments": [comments]}
                feedback_df = pd.DataFrame(feedback_data)
                
                try:
                    # Append the new feedback to the CSV file
                    feedback_df.to_csv("feedback.csv", mode="a", header=False, index=False)
                    st.success("Thank you for your feedback!")
                    # Clear the form inputs after submission
                    st.session_state.name = ""
                    st.session_state.email = ""
                    st.session_state.rating = 3
                    st.session_state.comments = ""
                except Exception as e:
                    st.error("Failed to save feedback. Please try again.")

    # Footer
    st.markdown("---")
