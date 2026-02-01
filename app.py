import streamlit as st
from rag_app import generate_answer

st.title(" Travel FAQ Assistant (RAG)")

query = st.text_input("Ask your travel question:")

if query:
    answer = generate_answer(query)
    st.write(answer)
