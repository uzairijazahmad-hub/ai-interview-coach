
import streamlit as st

st.set_page_config(
    page_title="AI Interview Coach",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 AI Interview Coach")
st.subheader("Your Personal AI Interview Trainer")

st.write(
    "Prepare for your dream job with AI-powered "
    "interview training and skill assessment."
)

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose a page",
    ["Home", "Interview Preparation", "About"]
)

if page == "Home":
    st.title("Welcome to AI Interview Coach!")
    st.write("Your journey towards interview success starts here.")

    col1, col2, col3 = st.columns(3)

    col1.metric("AI Training", "Available Soon")
    col2.metric("Skill Assessment", "Coming Soon")
    col3.metric("Mock Interview", "Coming Soon")

    st.info("Select Interview Preparation from the sidebar to begin.")

elif page == "Interview Preparation":
    st.title("Prepare for Your Interview")

    job_title = st.text_input(
        "Enter your desired job title",
        placeholder="e.g. Python Developer"
    )

    experience = st.selectbox(
        "Your experience level",
        ["Fresher", "Beginner", "Intermediate", "Experienced"]
    )

    language = st.selectbox(
        "Choose interview language",
        ["English", "Urdu"]
    )

    if st.button("Start Interview Preparation"):
        if job_title.strip():
            st.success("Your interview setup is ready!")
            st.write("**Job Title:**", job_title)
            st.write("**Experience:**", experience)
            st.write("**Language:**", language)
            st.info("AI interview generation will be added in the next phase.")
        else:
            st.warning("Please enter your job title.")

elif page == "About":
    st.title("About Our Project")
    st.write(
        "AI Interview Coach is an AI-powered platform "
        "designed to help students and job seekers prepare "
        "for interviews and evaluate their professional skills."
    )

st.divider()
st.caption("AI Interview Coach | Developed for AI for Everyone")
