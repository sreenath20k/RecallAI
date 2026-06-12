from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")

messages = [
    "Discuss AI project proposal",
    "Need to book movie tickets",
    "Rajagiri admission process",
    "Machine learning final year project",
    "Let's play football tomorrow"
]

query = "Find discussions about AI"

message_embeddings = model.encode(messages)
query_embedding = model.encode([query])

scores = cosine_similarity(query_embedding, message_embeddings)[0]

results = list(zip(messages, scores))

results.sort(key=lambda x: x[1], reverse=True)

for message, score in results:
    print(f"{score:.4f} -> {message}")