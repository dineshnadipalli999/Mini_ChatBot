import streamlit as st
import requests
st.title("AI ChatBot")
st.divider()
with st.form("Question Form"):
    Qn=st.text_input("Question", placeholder='Enter your question here...')
    btn=st.form_submit_button("Get Response")

    if btn:
        payload={
            "question": Qn
        }
        res=requests.post("http://127.0.0.1:8000/questionRoute", json=payload)
        st.write(res.json())