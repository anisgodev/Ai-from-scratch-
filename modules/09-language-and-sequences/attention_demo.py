# Self-attention for a 3-word sentence, in plain Python.
import math

words = ["apple", "fell", "it"]
Q = [[0.0, 2.0], [1.0, 0.0], [2.0, 0.5]]   # what each word looks for
K = [[2.0, 0.0], [0.0, 2.0], [1.0, 0.5]]   # what each word offers
V = [[1.0, 0.0], [0.0, 1.0], [0.5, 0.5]]   # what each word passes on
d = len(K[0])

def softmax(xs):
    exps = [math.exp(x - max(xs)) for x in xs]
    return [e / sum(exps) for e in exps]

for i, word in enumerate(words):
    # 1. scores: dot product of my query with every key, scaled
    scores = [sum(q * k for q, k in zip(Q[i], K[j])) / math.sqrt(d)
              for j in range(len(words))]
    # 2. weights: softmax turns scores into percentages
    w = softmax(scores)
    # 3. output: weighted average of the values
    out = [sum(w[j] * V[j][c] for j in range(len(words)))
           for c in range(d)]
    pct = "  ".join(f"{words[j]} {w[j]:.0%}" for j in range(len(words)))
    print(f"{word:>5} attends to: {pct}   output "
          f"[{out[0]:.2f}, {out[1]:.2f}]")
