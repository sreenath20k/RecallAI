import re

file_path = "data/realistic_chat_export.txt"

with open(file_path, "r", encoding="utf-8") as file:
    content = file.readlines()

pattern = r"(\d{1,2}/\d{1,2}/\d{2,4}),\s(.+?)\s-\s(.+?):\s(.+)"

messages = []

for line in content:
    match = re.match(pattern, line)

    if match:
        messages.append({
            "date": match.group(1),
            "time": match.group(2),
            "sender": match.group(3),
            "message": match.group(4)
        })


 


import json

with open("messages.json", "w", encoding="utf-8") as f:
    json.dump(messages, f, indent=4)

print(f"Messages saved successfully! ({len(messages)} messages)")