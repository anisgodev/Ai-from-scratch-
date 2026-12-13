# A tiny neural network that learns XOR, in plain Python.
# 2 inputs -> 3 hidden neurons (tanh) -> 1 output (sigmoid).
import math, random

random.seed(0)
data = [([0, 0], 0), ([0, 1], 1), ([1, 0], 1), ([1, 1], 0)]
H = 3     # hidden neurons
lr = 0.5  # learning rate

# small random starting weights (never all zero!)
W1 = [[random.uniform(-1, 1) for _ in range(2)] for _ in range(H)]
b1 = [0.0] * H
W2 = [random.uniform(-1, 1) for _ in range(H)]
b2 = 0.0

def sigmoid(z):
    return 1 / (1 + math.exp(-z))

def forward(x):
    h = [math.tanh(W1[j][0] * x[0] + W1[j][1] * x[1] + b1[j])
         for j in range(H)]
    p = sigmoid(sum(W2[j] * h[j] for j in range(H)) + b2)
    return h, p

for epoch in range(2001):
    loss = 0
    for x, y in data:
        h, p = forward(x)                       # forward pass
        loss += -math.log(p if y == 1 else 1 - p)
        dz2 = p - y                             # backward pass
        for j in range(H):
            dz1 = dz2 * W2[j] * (1 - h[j] ** 2)  # tanh slope
            W2[j] -= lr * dz2 * h[j]
            W1[j][0] -= lr * dz1 * x[0]
            W1[j][1] -= lr * dz1 * x[1]
            b1[j] -= lr * dz1
        b2 -= lr * dz2
    if epoch % 500 == 0:
        print(f"epoch {epoch:4d}   loss {loss / 4:.4f}")

for x, y in data:
    print(x, "->", round(forward(x)[1], 3), " target", y)
