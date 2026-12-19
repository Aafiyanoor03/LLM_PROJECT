import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="myapp_llm",
    layout="centered"
)

st.title("AI Interview Assistant")
st.caption("Launched by Aafiya Noor")
st.caption("This application generates Questions and Answers for Interviews")

role = st.selectbox(
    "Job role",
    ["Python Developer", "ML Developer", "Data Analyst",
     "Software Engineer", "Network Engineer", "DevOps Engineer"]
)

difficulty = st.selectbox(
    "Difficulty",
    ["Beginner", "Intermediate", "Advanced"]
)

model = st.selectbox(
    "Model",
    ["openai/gpt-oss-120b", 
     "openai/gpt-oss-safeguard-20b",
     "qwen/qwen3.8-27b",
     "openai/gpt-oss-20b"]
)
number = st.slider(
    "Select Number of Questions",
    1,       # Minimum
    10,      # Maximum
    5        # Default value
)

key = st.secrets["GROQ_API_KEY"]

prompt = (
    "Give number frequently asked interview Questions and Answers "
    "for the job role " + role +
    " with difficulty level " + difficulty
)

client = Groq(api_key=key)

if st.button("Generate"):
    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You are an expert and experienced technical interviewer"
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    st.write(response.choices[0].message.content)

st.caption("powered by GitHub and Streamlit")



        

