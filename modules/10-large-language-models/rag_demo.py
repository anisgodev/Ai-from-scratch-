# Retrieval-augmented generation (the retrieval half), in plain Python.
import math, re

documents = [
    "Apples are stored at 1 to 4 degrees and keep for several months.",
    "Oranges must not be stored below 5 degrees or the peel gets damaged.",
    "Our sorting machine rejects fruit lighter than 100 grams.",
    "Customers can return damaged fruit within 7 days for a refund.",
]
question = "At what temperature should we store oranges?"

STOP = {"a", "at", "be", "the", "or", "to", "and", "for", "must",
        "not", "can", "our", "what", "should", "we", "than", "of"}

def words(text):
    # lower case, drop common words, keep the first 5 letters
    # so that "store" and "stored" count as the same word
    return [w[:5] for w in re.findall(r"[a-z0-9]+", text.lower())
            if w not in STOP]

# 1. a tiny embedding: count how often each vocabulary word appears
vocab = sorted({w for d in documents + [question] for w in words(d)})

def embed(text):
    ws = words(text)
    return [ws.count(v) for v in vocab]

def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.sqrt(sum(x * x for x in a)) *
                  math.sqrt(sum(y * y for y in b)))

# 2. retrieve: score every document against the question
q = embed(question)
scores = [cosine(q, embed(d)) for d in documents]
for s, d in sorted(zip(scores, documents), reverse=True):
    print(f"{s:.2f}  {d[:52]}")

# 3. augment: put the best document into the prompt
best = documents[scores.index(max(scores))]
prompt = ("Answer using only this document.\n"
          f"Document: {best}\n"
          f"Question: {question}")
print("\nPrompt sent to the language model:\n" + prompt)
