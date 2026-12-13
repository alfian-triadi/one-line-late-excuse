import os

LINE = "Sorry I'm late: I arrived early, panicked about looking eager, went home, and came back late."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
