import json

with open("messages.json", "r", encoding="utf-8") as f:
    messages = json.load(f)

chunk_size = 10

chunks = []

for i in range(0, len(messages), chunk_size):

    group = messages[i:i + chunk_size]

    combined_text = ""

    for msg in group:
        combined_text += (
    f"{msg['date']} {msg['time']} - "
    f"{msg['sender']}: {msg['message']}\n"
)

    chunks.append({
        "chunk_id": len(chunks),
        "text": combined_text
    })

with open("chunks.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, indent=4)

print(f"Created {len(chunks)} chunks")