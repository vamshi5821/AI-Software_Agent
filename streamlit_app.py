import streamlit as st
import requests

st.set_page_config(
    page_title="AI Software Agent",
    layout="wide"
)

st.title("🤖 AI Software Development Agent")

user_prompt = st.text_area(
    "Enter Requirement",
    height=200
)

if st.button("Generate"):

    with st.spinner("Generating..."):

        response = requests.post(
            "http://127.0.0.1:8000/chat",
            json={
                "prompt": user_prompt
            }
        )

        result = response.json()

        st.markdown(result["response"])