from datetime import datetime, timedelta
import random

messages = []

current_time = datetime(2025, 1, 1, 19, 0)

def add_message(sender, text):
    global current_time

    date_str = current_time.strftime("%d/%m/%Y")
    time_str = current_time.strftime("%I:%M %p")

    messages.append(
        f"{date_str}, {time_str} - {sender}: {text}"
    )

    current_time += timedelta(
        minutes=random.randint(2, 60)
    )


# ==================================================
# INTERNSHIP STORYLINE
# ==================================================

add_message("Rahul", "Did you apply for the internship?")
add_message("Sreenath", "Not yet. I am updating my resume.")
add_message("Rahul", "Which company?")
add_message("Sreenath", "An AI startup working on workflow automation.")

current_time += timedelta(days=7)

add_message("Sreenath", "I submitted the internship application today.")
add_message("Rahul", "Good luck!")

current_time += timedelta(days=12)

add_message("Sreenath", "I got shortlisted for the interview.")
add_message("Rahul", "That's great news.")

current_time += timedelta(days=5)

add_message("Rahul", "How was the interview?")
add_message("Sreenath", "It went well.")

current_time += timedelta(days=10)

add_message("Sreenath", "I received the internship offer today.")
add_message("Rahul", "Congratulations!")


# ==================================================
# COLLEGE ADMISSION STORYLINE
# ==================================================

current_time += timedelta(days=15)

add_message("Rahul", "Did you decide which college to join?")
add_message("Sreenath", "I am comparing Rajagiri and Sahrdaya.")
add_message("Rahul", "Rajagiri has better placements.")

current_time += timedelta(days=20)

add_message("Sreenath", "I received the allotment result.")
add_message("Rahul", "Which college did you get?")

current_time += timedelta(days=2)

add_message("Sreenath", "I got Rajagiri.")
add_message("Rahul", "Nice choice.")


# ==================================================
# RECALLAI STORYLINE
# ==================================================

current_time += timedelta(days=30)

add_message("Rahul", "Any new project ideas?")
add_message("Sreenath", "I want to build RecallAI.")

add_message("Rahul", "What is that?")
add_message(
    "Sreenath",
    "An AI assistant that remembers WhatsApp conversations."
)

current_time += timedelta(days=7)

add_message(
    "Sreenath",
    "The parser is complete."
)

add_message(
    "Rahul",
    "Great progress."
)

current_time += timedelta(days=7)

add_message(
    "Sreenath",
    "Embeddings are working."
)

add_message(
    "Sreenath",
    "FAISS retrieval is working too."
)

current_time += timedelta(days=7)

add_message(
    "Sreenath",
    "The RAG pipeline is complete."
)

add_message(
    "Rahul",
    "RecallAI is becoming impressive."
)


# ==================================================
# PONDICHERRY TRIP
# ==================================================

current_time += timedelta(days=10)

add_message(
    "Rahul",
    "Should we plan the Pondicherry trip?"
)

add_message(
    "Sreenath",
    "Yes."
)

current_time += timedelta(days=3)

add_message(
    "Rahul",
    "Train tickets booked today."
)

add_message(
    "Sreenath",
    "What's the budget?"
)

add_message(
    "Rahul",
    "Around 5000 rupees."
)

current_time += timedelta(days=20)

add_message(
    "Sreenath",
    "The trip was amazing."
)

add_message(
    "Rahul",
    "The beach was beautiful."
)


# ==================================================
# PLACEMENTS
# ==================================================

current_time += timedelta(days=20)

add_message(
    "Rahul",
    "Placement training starts next week."
)

add_message(
    "Sreenath",
    "I need to update my resume."
)

add_message(
    "Rahul",
    "A new company is visiting campus."
)

add_message(
    "Sreenath",
    "I should practice aptitude questions."
)


# ==================================================
# FOOTBALL
# ==================================================

current_time += timedelta(days=10)

add_message(
    "Rahul",
    "Did you watch the Brazil match?"
)

add_message(
    "Sreenath",
    "Yes. The goalkeeper was excellent."
)

add_message(
    "Rahul",
    "That goal was unbelievable."
)


# ==================================================
# MOVIES
# ==================================================

current_time += timedelta(days=5)

add_message(
    "Rahul",
    "Have you booked the movie tickets?"
)

add_message(
    "Sreenath",
    "Not yet."
)

add_message(
    "Rahul",
    "The reviews are very good."
)

# ==================================================
# SAVE
# ==================================================

with open(
    "data/realistic_chat_export.txt",
    "w",
    encoding="utf-8"
) as f:

    f.write("\n".join(messages))

print(
    f"Generated {len(messages)} realistic messages"
)