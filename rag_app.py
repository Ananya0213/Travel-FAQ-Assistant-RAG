import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
import google.generativeai as genai

genai.configure(api_key="YOUR_GEMINI_API_KEY")

with open("faqs.txt", "r") as f:
    documents = f.read().split("\n\n")

model = SentenceTransformer("all-MiniLM-L6-v2")
doc_embeddings = model.encode(documents)

dimension = doc_embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(doc_embeddings))

def retrieve_context(query, k=2):
    query_embedding = model.encode([query])
    distances, indices = index.search(np.array(query_embedding), k)
    return "\n".join([documents[i] for i in indices[0]])

def generate_answer(query):
    context = retrieve_context(query)

    prompt = f"""
    You are a travel assistant.
    Use the following information to answer the question.

    Context:
    {context}

    Question:
    {query}
    """

    response = genai.GenerativeModel("gemini-pro").generate_content(prompt)
    return response.text
