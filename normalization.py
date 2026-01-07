import re

def normalize_text(text):
    # lowercase
    text = text.lower()

    # replace long dashes with space
    text = text.replace("--", " ")

    # remove punctuation except apostrophes
    text = re.sub(r"[^a-z\s']", " ", text)

    # collapse multiple spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()


with open("data/poe.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()

normalized_text = normalize_text(raw_text)

with open("data/poe_normalized.txt", "w", encoding="utf-8") as f:
    f.write(normalized_text)

print(normalized_text[:500])
