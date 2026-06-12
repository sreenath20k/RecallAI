import json
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load messages
with open("messages.json", "r", encoding="utf-8") as f:
    messages = json.load(f)

# Extract only message text
message_texts = [msg["message"] for msg in messages]

# Load model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Create embeddings
message_embeddings = model.encode(message_texts)

# User query
query = input("Ask RecallAI: ")

query_embedding = model.encode([query])

scores = cosine_similarity(query_embedding, message_embeddings)[0]

results = list(zip(messages, scores))

results.sort(key=lambda x: x[1], reverse=True)

print("\nTop Results:\n")

for result, score in results[:5]:
    print(f"[Score: {score:.4f}]")
    print(result)
    print("-" * 50)