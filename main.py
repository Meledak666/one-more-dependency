import os

TEXT = (
    "2:17 a.m., Maya: I need one more dependency — I hallucinated the tiny "
    "helper `retry-gently` at 2:09, wrote 80 lines on its API, and reality "
    "has until your 9 a.m. demo to catch up."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(TEXT)
