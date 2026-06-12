import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# Load chunks
with open("chunks.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

# Extract chunk text
chunk_texts = [chunk["text"] for chunk in chunks]

print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Generating chunk embeddings...")

embeddings = model.encode(chunk_texts)

embeddings = np.array(embeddings).astype("float32")

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

faiss.write_index(index, "chunk_index.faiss")

print(f"Indexed {len(chunk_texts)} chunks")
print("Chunk index saved successfully!")