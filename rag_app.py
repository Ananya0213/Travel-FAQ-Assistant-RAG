import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
import google.generativeai as genai

import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

with open("faqs.txt", "r", encoding="utf-8") as f:
    documents = f.read().split("\n\n")

embedder = SentenceTransformer("all-MiniLM-L6-v2")
doc_embeddings = embedder.encode(documents)

dimension = doc_embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(doc_embeddings))

def retrieve_context(query, k=2):
    query_embedding = embedder.encode([query])
    _, indices = index.search(np.array(query_embedding), k)
    return "\n".join([documents[i] for i in indices[0]])

def generate_answer(query):
    context = retrieve_context(query)

    prompt = f"""
Answer the question using ONLY the information below.

Context:
{context}

Question:
{query}
"""

    model = genai.GenerativeModel("gemini-2.5-flash-lite")
    response = model.generate_content(prompt)
    return response.text
