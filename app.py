import streamlit as st

st.title("TalentScout AI Hiring Assistant")

# Initialize session state
if "stage" not in st.session_state:
    st.session_state.stage = "greeting"

if "candidate_data" not in st.session_state:
    st.session_state.candidate_data = {}

if "messages" not in st.session_state:
    st.session_state.messages = []

# Greeting message
if st.session_state.stage == "greeting":
    greeting_message = """
    Welcome to TalentScout 👋  
    I will assist with your initial screening.  
    Let's begin with your Full Name.
    """
    st.session_state.messages.append(("assistant", greeting_message))
    st.session_state.stage = "collect_name"

# Display chat history
for role, message in st.session_state.messages:
    with st.chat_message(role):
        st.write(message)

# Chat input
user_input = st.chat_input("Type your response...")

if user_input:
    st.session_state.messages.append(("user", user_input))

    if st.session_state.stage == "collect_name":
        st.session_state.candidate_data["full_name"] = user_input
        st.session_state.messages.append(("assistant", "Please provide your Email Address."))
        st.session_state.stage = "collect_email"

    elif st.session_state.stage == "collect_email":
        st.session_state.candidate_data["email"] = user_input
        st.session_state.messages.append(("assistant", "Please provide your Phone Number."))
        st.session_state.stage = "collect_phone"

    elif st.session_state.stage == "collect_phone":
        st.session_state.candidate_data["phone"] = user_input
        st.session_state.messages.append(("assistant", "Years of Experience?"))
        st.session_state.stage = "collect_experience"

    elif st.session_state.stage == "collect_experience":
        st.session_state.candidate_data["experience"] = user_input
        st.session_state.messages.append(("assistant", "Desired Position(s)?"))
        st.session_state.stage = "collect_position"

    elif st.session_state.stage == "collect_position":
        st.session_state.candidate_data["position"] = user_input
        st.session_state.messages.append(("assistant", "Current Location?"))
        st.session_state.stage = "collect_location"

    elif st.session_state.stage == "collect_location":
        st.session_state.candidate_data["location"] = user_input
        st.session_state.messages.append(("assistant", "Please list your Tech Stack (languages, frameworks, tools)."))
        st.session_state.stage = "collect_techstack"

    elif st.session_state.stage == "collect_techstack":
        st.session_state.candidate_data["tech_stack"] = user_input
        st.session_state.messages.append(("assistant", "Thank you. Generating technical screening questions..."))
        st.session_state.stage = "generate_questions"

    st.rerun()