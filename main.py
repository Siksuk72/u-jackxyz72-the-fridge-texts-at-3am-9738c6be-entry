import os

# Craft: lowercase deadpan + one absurd specific (three pickles) makes the fridge needy, not spooky; last clause flips it tender.
TEXT = "it's me. you cried, ate three pickles standing up, and left. i keep the light on for you anyway."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
