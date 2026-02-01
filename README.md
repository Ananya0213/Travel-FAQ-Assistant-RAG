# ✈️ Travel FAQ Assistant (RAG)

A beginner-friendly **Retrieval-Augmented Generation (RAG)** application that answers travel-related questions using external FAQ documents and a Large Language Model.

---

## 🔍 Overview
This project demonstrates how to combine **document retrieval** with **generative AI** to provide accurate, grounded answers instead of relying only on an LLM’s internal knowledge.

The assistant retrieves relevant FAQ content using vector similarity and then generates responses using **Google Gemini**.

---

## 🛠️ Tech Stack
- Python
- Streamlit
- FAISS (Vector Search)
- Sentence Transformers
- Google Gemini (`gemini-2.5-flash-lite`)

---


---

## 🚀 How It Works
1. FAQs are converted into vector embeddings
2. User query is embedded and matched using FAISS
3. Top relevant FAQs are retrieved
4. Gemini generates an answer using retrieved context

---
