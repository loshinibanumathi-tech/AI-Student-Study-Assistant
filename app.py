import streamlit as st

# Page configuration
st.set_page_config(
    page_title="AI Student Study Assistant",
    page_icon="📚"
)

# Title
st.title("📚 AI Student Study Assistant")

st.write("Welcome! Your personal AI learning assistant.")

# Student input
name = st.text_input("Enter your name")

subject = st.selectbox(
    "Select Subject",
    ["Python", "Machine Learning", "Artificial Intelligence", "DBMS"]
)

topic = st.text_input("Enter Topic")

# Button
if st.button("Generate Study Help"):

    if name and topic:
        st.success(f"Hello {name}!")
        st.write("Selected Subject:", subject)
        st.write("Selected Topic:", topic)
        st.info("Your AI Study Assistant is ready!")
    else:
        st.warning("Please enter your name and topic.")
