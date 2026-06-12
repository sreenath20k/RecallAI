import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# Load messages
with open("messages.json", "r", encoding="utf-8") as f:
    messages = json.load(f)

message_texts = [msg["message"] for msg in messages]

print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Generating embeddings...")

embeddings = model.encode(message_texts)

embeddings = np.array(embeddings).astype("float32")

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

faiss.write_index(index, "message_index.faiss")

print(f"Indexed {len(message_texts)} messages")
print("FAISS index saved successfully")