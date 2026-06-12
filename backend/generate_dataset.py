from datetime import datetime, timedelta

conversations = {
    "college": [
        "Have you decided which college to join?",
        "I am considering Rajagiri and Sahrdaya.",
        "Rajagiri seems to have better placements.",
        "Did you check the cutoff ranks?",
        "The admission process starts next week.",
        "I am waiting for the allotment result.",
        "What branch are you planning to take?",
        "Information Technology looks interesting.",
        "I heard the faculty is good.",
        "Let's compare the colleges before deciding."
    ],

    "ai": [
        "Did you start the AI project?",
        "I am working on semantic search.",
        "The embeddings are working now.",
        "FAISS retrieval is very fast.",
        "We should build a RAG pipeline.",
        "The parser is complete.",
        "Chunk retrieval is working.",
        "Now we need answer generation.",
        "Let's test the retrieval quality.",
        "This project is becoming interesting."
    ],

    "movies": [
        "Have you booked the movie tickets?",
        "The trailer looks amazing.",
        "Let's go for the first show.",
        "I liked the ending.",
        "That movie was worth watching.",
        "The action scenes were great.",
        "Who is coming for the movie?",
        "Let's book the tickets tonight.",
        "The reviews look positive.",
        "I want to watch it this weekend."
    ],

    "football": [
        "Did you watch the match yesterday?",
        "Brazil played really well.",
        "That goal was unbelievable.",
        "Who is your favorite player?",
        "Let's play football this evening.",
        "The goalkeeper was excellent.",
        "The referee made a bad decision.",
        "The match was exciting.",
        "I support Brazil.",
        "Football is my favorite sport."
    ],

    "hostel": [
        "How is hostel life going?",
        "The food was much better today.",
        "WiFi is still very slow.",
        "My roommate went home.",
        "The hostel gate closed early.",
        "The room is comfortable.",
        "I need better internet.",
        "The mess food is improving.",
        "The hostel is crowded today.",
        "Let's meet in the common room."
    ]
}

messages = []

current_time = datetime(2025, 1, 1, 18, 0)

for topic, conversation in conversations.items():

    for _ in range(5):

        for msg in conversation:

            sender = "Rahul" if len(messages) % 2 == 0 else "Sreenath"

            date_str = current_time.strftime("%d/%m/%Y")
            time_str = current_time.strftime("%I:%M %p")

            messages.append(
                f"{date_str}, {time_str} - {sender}: {msg}"
            )

            current_time += timedelta(minutes=2)

with open("data/sample_chat_english.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(messages))

print(f"Generated {len(messages)} messages")