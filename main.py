import os

TEXT = "By 2027, AI will do my job faster, cheaper, and with fewer meetings — I'll just be the human it blames in the report."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
