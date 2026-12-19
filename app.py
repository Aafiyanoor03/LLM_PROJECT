import streamlit as st
import groq

st.set_page_config(
    page_title="myapp_llm",
    layout="centered"
)

st.title("AI Interview Assistant")
st.caption("Launched by Aafiya Noor")
st.caption("this requiement for question and answer")
role = st.selectbox("job role",["python developer","ML Developer","Data Analyst","Engineer" , "devOps Engineer", "network Engineer"])
role = st.selectbox("Job role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "Network Engineer"])
role = st.selectbox("Difficulty",["Beginner", "Intermediate", "Advanced"])
