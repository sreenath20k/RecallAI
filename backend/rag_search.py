import json
import faiss
import numpy as np

from groq import Groq
from sentence_transformers import SentenceTransformer

from config import GROQ_API_KEY

# --------------------
# Load Groq Client
# --------------------

client = Groq(api_key=GROQ_API_KEY)

# --------------------
# Load Chunks
# --------------------

with open("chunks.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

# --------------------
# Load FAISS Index
# --------------------

index = faiss.read_index("chunk_index.faiss")

# --------------------
# Embedding Model
# --------------------

model = SentenceTransformer("all-MiniLM-L6-v2")
DEBUG = False

def retrieve_context(query):

    query_embedding = model.encode([query])
    query_embedding = np.array(query_embedding).astype("float32")

    k = 5

    distances, indices = index.search(query_embedding, k)

    retrieved_context = ""

    for i in indices[0]:
        retrieved_context += chunks[i]["text"]
        retrieved_context += "\n\n"

    return retrieved_context

# --------------------
# User Query Loop
# --------------------

while True:

    query = input("\nAsk RecallAI: ")

    if query.lower() == "exit":
        print("Goodbye!")
        break

    retrieved_context = retrieve_context(query)
    if DEBUG:
     print("\n===== Retrieved Context =====\n")
     print(retrieved_context)

    # --------------------
    # Prompt
    # --------------------

    prompt = f"""
You are RecallAI.

You help users remember information from their past conversations.

Answer naturally.

Summarize the important points.

Do not list every message individually unless explicitly requested.

Use ONLY the conversation context provided.

Conversation Context:

{retrieved_context}

Question:

{query}
"""

    # --------------------
    # Groq LLM Call
    # --------------------

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    print("\n===== RecallAI Answer =====\n")
    print(response.choices[0].message.content)