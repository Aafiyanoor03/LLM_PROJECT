
import streamlit as st
from groq import Groq

# Page configuration
st.set_page_config(
    page_title="myapp_llm",
    layout="centered"
)

# Application heading
st.title("AI Interview Assistant")
st.caption("Launched by Aafiya Noor")
st.caption("This application generates Questions and Answers for Interviews")

# User inputs
role = st.selectbox(
    "Job Role",
    [
        "Python Developer",
        "ML Developer",
        "Data Analyst",
        "Software Engineer",
        "Network Engineer",
        "DevOps Engineer"
    ]
)

difficulty = st.selectbox(
    "Difficulty",
    ["Beginner", "Intermediate", "Advanced"]
)

model = st.selectbox(
    "Model",
    [
        "qwen/qwen3-32b",
        "openai/gpt-oss-20b",
        "openai/gpt-oss-safeguard-20b"
    ]
)

# API key
key = st.secrets["GROQ_API_KEY"]

# Initialize Groq client
client = Groq(api_key=key)

# Generate button
if st.button("Generate"):

    prompt = f"""
    Give 5 frequently asked interview questions and answers
    for the job role: {role}
    Difficulty level: {difficulty}

    Provide clear explanations and practical examples.
    """

    with st.spinner("Generating interview questions..."):

        try:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert and experienced technical interviewer."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.3
            )

            st.subheader("Interview Questions and Answers")
            st.write(response.choices[0].message.content)

        except Exception as e:
            st.error(f"Error: {e}")
