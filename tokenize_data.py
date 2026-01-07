with open("data/poe_normalized.txt", "r", encoding="utf-8") as f:
    text = f.read()

# tokenize by whitespace
tokens = text.split()

print("Number of tokens:", len(tokens))
print("First 50 tokens:")
print(tokens[:50])
