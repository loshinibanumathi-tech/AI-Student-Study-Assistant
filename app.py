
import streamlit as st
from google import genai

# Page configuration
st.set_page_config(
    page_title="AI Student Study Assistant",
    page_icon="📚"
)

st.title("📚 AI Student Study Assistant")
st.write("Your personal AI learning assistant!")

# Student details
name = st.text_input("Enter your name")

subject = st.selectbox(
    "Select Subject",
    ["Python", "Machine Learning", "Artificial Intelligence", "DBMS"]
)

topic = st.text_input("Enter the topic you want to learn")

# Generate AI response
if st.button("Generate Study Help"):

    if not name or not topic:
        st.warning("Please enter your name and topic.")

    elif "GEMINI_API_KEY" not in st.secrets:
        st.error("Gemini API key is not configured yet.")

    else:
        try:
            client = genai.Client(
                api_key=st.secrets["GEMINI_API_KEY"]
            )

            prompt = f"""
            You are a friendly student learning assistant.

            Student name: {name}
            Subject: {subject}
            Topic: {topic}

            Explain the topic in simple English.
            Give real-time examples.
            Provide 3 important questions.
            """

            with st.spinner("AI is generating your answer..."):

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",,
                    contents=prompt
                )

            st.success(f"Hello {name}! Here is your study guide.")
            st.markdown(response.text)

        except Exception as e:
            st.error(f"Something went wrong: {e}")

