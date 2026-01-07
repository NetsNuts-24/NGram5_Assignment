from collections import defaultdict

# load tokens
with open("data/poe_normalized.txt", "r", encoding="utf-8") as f:
    tokens = f.read().split()

N = 5

# count model
count_model = defaultdict(lambda: defaultdict(int))

for i in range(len(tokens) - N + 1):
    context = tuple(tokens[i:i+N-1])
    target = tokens[i+N-1]
    count_model[context][target] += 1

# probability model
prob_model = {}

for context, next_words in count_model.items():
    total = sum(next_words.values())
    prob_model[context] = {
        word: count / total
        for word, count in next_words.items()
    }

# inspect
sample_context = list(prob_model.keys())[100]
print("Sample context:", sample_context)
print("Next-word probabilities:")
for word, prob in prob_model[sample_context].items():
    print(f"  {word}: {prob:.3f}")
