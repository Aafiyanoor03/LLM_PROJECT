import streamlit as st 
from groq import Groq
st.set_page_config(page_title = "MY_OWN_LLM" , layout = "centered")
st.title("AI interview Assistant")
st.caption("Launched by Aafiya noor")
st.caption("this apllication wil give you QnA")   
role = st.selectbox("Job role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "Network Engineer"])
difficulty = st.selectbox("Difficulty",["Beginner", "Intermediate", "Advanced"]) 
mymodel = st.selectbox("model",["openai/gpt-oss-120b","openai/gpt-oss-20b"])
questions = st.slider("Number of Interview Questions", 1, 10, 5)
key = st.secrets['GROQ_API_KEY']
prompt = "Give " + str(questions) + " Frequently asked interview questions with answers for the job role " + role + " with " + difficulty + " difficulty level"
client = Groq(api_key=key)
if st.button("Generate"):
    response = client.chat.completions.create(
        model=mymodel,
        messages=[
            {
                "role": "system",
                "content": "You are an expert and experienced technical interviewer",
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=0.3,
    )
    st.write(response.choices[0].message.content)
st.caption("Powered by Github and Streamlit")

        

