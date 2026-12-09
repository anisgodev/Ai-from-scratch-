import math

# Clean fruit data from Module 3
# (weight in 100 g, colour, label: 1 = orange, 0 = apple)
data = [(1.5, 0.20, 0), (2.0, 0.90, 1), (1.6, 0.85, 1),
        (2.05, 0.88, 1), (1.38, 0.31, 0), (1.9, 0.47, 0)]

def sigmoid(z):
    return 1 / (1 + math.exp(-z))

w1, w2, b = 0.0, 0.0, 0.0    # start knowing nothing
learning_rate = 1.0

for step in range(1001):
    g1 = g2 = gb = 0.0
    loss = 0.0
    for weight, colour, y in data:
        p = sigmoid(w1 * weight + w2 * colour + b)   # predict (4.4)
        loss += -(y * math.log(p) + (1 - y) * math.log(1 - p))  # (4.5)
        g1 += (p - y) * weight          # slopes: (p - y) * x (4.5)
        g2 += (p - y) * colour
        gb += (p - y)
    n = len(data)
    w1 -= learning_rate * g1 / n        # step downhill (4.6)
    w2 -= learning_rate * g2 / n
    b  -= learning_rate * gb / n
    if step in (0, 10, 100, 1000):
        print(f"step {step:4d}  loss {loss / n:.3f}")

print(f"w1 = {w1:.2f}, w2 = {w2:.2f}, b = {b:.2f}")
p = sigmoid(w1 * 1.7 + w2 * 0.85 + b)
print(f"170 g, colour 0.85 -> P(orange) = {p:.2f}")
