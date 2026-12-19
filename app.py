import streamlit as st
import groq

st.set_page_config(
    page_title="myapp_llm",
    layout="centered"
)

st.title("AI Interview Assistant")
st.caption("Launched by Aafiya Noor")
st.caption("This application generates Questions and Answers for Interviews")
role = st.selectbox("job role",["python developer","ML Developer","Data Analyst","Engineer" , "devOps Engineer", "network Engineer"])
role = st.selectbox("Job role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "Network Engineer"])
role = st.selectbox("Difficulty",["Beginner", "Intermediate", "Advanced"])
model = st.selectbox("model", ["qwen/qwen3.8-27b","openai/gpt-oss-safeguard-20b","openai/gpt-oss-20b"])
key = st.secrets[Groq_api_key]
prompt = "give 5 frequently asked interview Question anf Answer fot the job role" + role + "with" + "difficult level"
client = Groq(api_key = key)
if st.button("Generate"):
response = client.chat.compliment.create(
    model = mymodel,
    message = [
        {
            "role" : "system",
        "content" : "you are an expert and experienced technical interviewer "},
        {
            "role" : "user",
            "content" : prompt
        } ],
    temperature = 0.3
)
st.write(response.choices[0].message.content)
