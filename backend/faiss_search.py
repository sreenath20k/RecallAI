import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# Load messages
with open("messages.json", "r", encoding="utf-8") as f:
    messages = json.load(f)

# Load index
index = faiss.read_index("message_index.faiss")

model = SentenceTransformer("all-MiniLM-L6-v2")

query = input("Ask RecallAI: ")

query_embedding = model.encode([query])

query_embedding = np.array(query_embedding).astype("float32")

k = 5

distances, indices = index.search(query_embedding, k)

print("\nTop Results:\n")

for i in indices[0]:
    print(messages[i])
    print("-" * 50)