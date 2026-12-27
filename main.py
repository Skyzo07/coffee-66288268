import os

LINE = "Sorry I'm slow — Monday packed in like wet grounds, everything's clogged, and someone's crying by the sink."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
