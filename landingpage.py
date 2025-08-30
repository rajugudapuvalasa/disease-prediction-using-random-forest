import streamlit as st
import pandas as pd
import os
import infer

# Path for storing user credentials
USERS_FILE = "users.csv"

# --------- Helper Functions ---------
def load_users():
    """Load the user credentials from the CSV file as strings."""
    if os.path.isfile(USERS_FILE) and os.path.getsize(USERS_FILE) > 0:
        return pd.read_csv(USERS_FILE, dtype=str)
    else:
        # Create an empty DataFrame with username and password columns
        return pd.DataFrame(columns=["username", "password"])

def save_user(username, password):
    """Append a new user to the CSV file."""
    users_df = load_users()
    new_user = {"username": username, "password": password}
    # Using pd.concat instead of .append (deprecated in pandas 2.0+)
    users_df = pd.concat([users_df, pd.DataFrame([new_user])], ignore_index=True)
    users_df.to_csv(USERS_FILE, index=False)

# --------- Sign Up Page ---------
def signup_page():
    st.title("Sign Up")
    username = st.text_input("Choose a Username", key="signup_username").strip()
    password = st.text_input("Choose a Password", type="password", key="signup_password").strip()
    confirm_password = st.text_input("Confirm Password", type="password", key="confirm_password").strip()
    
    if st.button("Sign Up"):
        if password != confirm_password:
            st.error("Passwords do not match.")
        else:
            users_df = load_users()
            if username in users_df["username"].values:
                st.error("Username already exists. Please choose another.")
            else:
                save_user(username, password)
                st.success("Account created successfully! You can now log in.")

# --------- Login Page ---------
def login_page():
    st.title("Login")
    username = st.text_input("Username", key="login_username").strip()
    password = st.text_input("Password", type="password", key="login_password").strip()
    
    if st.button("Login"):
        users_df = load_users()
        if username in users_df["username"].values:
            # Retrieve stored password for the user
            stored_password = users_df[users_df["username"] == username]["password"].values[0]
            if password == stored_password:
                st.session_state.logged_in = True
                st.session_state.username = username
            else:
                st.error("Incorrect password.")
        else:
            st.error("Username not found. Please sign up first.")

# --------- Landing Page (After Login) ---------


# --------- Main Application Flow ---------
# Initialize the login state if not already set.
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# Sidebar to choose between Login and Sign Up when not logged in.
if not st.session_state.logged_in:
    page = st.sidebar.radio("Select Page", ["Login", "Sign Up"])
    if page == "Login":
        login_page()
    else:
        signup_page()
else:
    infer.diagnose()
