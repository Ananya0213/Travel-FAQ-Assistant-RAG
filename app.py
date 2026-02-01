import streamlit as st
from rag_app import generate_answer

st.set_page_config(page_title="Travel FAQ Assistant", layout="centered")

st.title("✈️ Travel FAQ Assistant (RAG)")

query = st.text_input("Ask your travel question:")

if query:
    with st.spinner("Generating answer..."):
        answer = generate_answer(query)
        st.write(answer)
