import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# Load chunks
with open("chunks.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

# Load FAISS index
index = faiss.read_index("chunk_index.faiss")

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# User query
query = input("Ask RecallAI: ")

# Generate query embedding
query_embedding = model.encode([query])

query_embedding = np.array(query_embedding).astype("float32")

# Number of results
k = 5

# Search
distances, indices = index.search(query_embedding, k)

print("\nTop Conversation Chunks:\n")

for rank, i in enumerate(indices[0], start=1):

    print(f"\n===== Result {rank} =====\n")

    print(chunks[i]["text"])

    print("\n" + "=" * 50)