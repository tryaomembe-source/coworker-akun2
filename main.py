import os

line = (
    "My AI coworker got promoted before me: never sleeps, never "
    "gossips, and still takes credit for work it did in 4 seconds."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
