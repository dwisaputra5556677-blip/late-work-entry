import os

ENTRY = "Sorry I'm late — my alarm clock filed for divorce, took the snooze button, and left me custody of Monday."

def validate(entry):
    assert 1 <= len(entry) <= 140, "gate 1-140 chars"
    assert entry.strip() and "\n" not in entry, "one line, not blank"

validate(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
print(len(ENTRY))
