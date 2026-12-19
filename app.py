
import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="myapp_llm",
    layout="centered"
)

st.title("AI Interview Assistant")
st.caption("Launched by Aafiya Noor")
st.caption("This application generates Questions and Answers for Interviews")

# Job Role
role = st.selectbox(
    "Job role",
    ["Python Developer", "ML Developer", "Data Analyst",
     "Software Engineer", "Network Engineer", "DevOps Engineer"]
)

# Difficulty Level
difficulty = st.selectbox(
    "Difficulty",
    ["Beginner", "Intermediate", "Advanced"]
)

# Number of Questions Slider
number = st.slider(
    "Select Number of Questions",
    min_value=1,
    max_value=10,
    value=5,
    step=1
)

# Model Selection
model = st.selectbox(
    "Model",
    ["openai/gpt-oss-120b",
     "openai/gpt-oss-safeguard-20b",
     "qwen/qwen3.8-27b",
     "openai/gpt-oss-20b"]
)

# Groq API Key
key = st.secrets["GROQ_API_KEY"]

# Prompt
prompt = (
    "Give " + str(number) +
    " frequently asked interview Questions and Answers "
    "for the job role " + role +
    " with difficulty level " + difficulty
)

# Groq Client
client = Groq(api_key=key)

# Generate Button
if st.button("Generate"):
    with st.spinner("Generating interview questions and answers..."):

        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert and experienced technical interviewer. Generate clear and accurate interview questions and answers."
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

# Footer
st.caption("Powered by GitHub and Streamlit")


        

