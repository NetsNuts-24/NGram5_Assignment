from collections import defaultdict

# load tokens
with open("data/poe_normalized.txt", "r", encoding="utf-8") as f:
    tokens = f.read().split()

N = 5

# model[context][next_word] = count
model = defaultdict(lambda: defaultdict(int))

# build 5-grams
for i in range(len(tokens) - N + 1):
    context = tuple(tokens[i:i+N-1])   # 4 words
    target = tokens[i+N-1]             # next word
    model[context][target] += 1

# inspect model
print("Number of unique contexts:", len(model))

# print a sample context
sample_context = list(model.keys())[100]
print("\nSample context:", sample_context)
print("Next-word counts:", dict(model[sample_context]))
