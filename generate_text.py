import random
from collections import defaultdict

# load tokens
with open("data/poe_normalized.txt", "r", encoding="utf-8") as f:
    tokens = f.read().split()

N = 5

# build count model
count_model = defaultdict(lambda: defaultdict(int))

for i in range(len(tokens) - N + 1):
    context = tuple(tokens[i:i+N-1])
    target = tokens[i+N-1]
    count_model[context][target] += 1

# convert to probability model
prob_model = {}
for context, next_words in count_model.items():
    total = sum(next_words.values())
    prob_model[context] = {
        word: count / total
        for word, count in next_words.items()
    }


def generate_text(seed_text, length=50):
    seed_tokens = seed_text.lower().split()
    output = seed_tokens[:]

    for _ in range(length):
        found = False

        # try contexts of size 4 → 1
        for k in range(4, 0, -1):
            context = tuple(output[-k:])

            if context in prob_model:
                next_words = list(prob_model[context].keys())
                probabilities = list(prob_model[context].values())
                next_word = random.choices(next_words, probabilities)[0]
                output.append(next_word)
                found = True
                break

        if not found:
            break

    return " ".join(output)



# ---- TEST GENERATION ----
if __name__ == "__main__":
    seed = "My next thought concerned"
    generated = generate_text(seed, length=60)
    print("\nSeed:", seed)
    print("Generated text:\n")
    print(generated)
