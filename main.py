import os

line = "Sorry I'm late — I held the door for one person, then seven more, and the manager just handed me next week's shift schedule."
try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
except OSError:
    pass
print(line)
