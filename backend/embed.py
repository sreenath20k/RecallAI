from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

texts = [
    "AI Project",
    "Machine Learning Project",
    "Movie Ticket Booking"
]

embeddings = model.encode(texts)

print("Embedding shape:", embeddings.shape)