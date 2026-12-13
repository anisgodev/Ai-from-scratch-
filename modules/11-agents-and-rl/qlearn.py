# Q-learning for the orchard robot, in plain Python.
import random

ROWS, COLS = 4, 4
START, BASKET, POND = (3, 0), (0, 3), {(1, 2), (2, 1)}
MOVES = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}

def step(state, action):
    r = min(max(state[0] + MOVES[action][0], 0), ROWS - 1)
    c = min(max(state[1] + MOVES[action][1], 0), COLS - 1)
    if (r, c) == BASKET:
        return (r, c), 10, True       # reached the basket
    if (r, c) in POND:
        return (r, c), -10, True      # fell in the pond
    return (r, c), -1, False          # every other step costs 1

def train(episodes=300, alpha=0.5, gamma=0.9, epsilon=0.1, seed=1):
    rnd = random.Random(seed)
    Q = {((r, c), a): 0.0 for r in range(ROWS) for c in range(COLS)
         for a in MOVES}
    totals = []
    for _ in range(episodes):
        s, done, total, n = START, False, 0, 0
        while not done and n < 100:
            if rnd.random() < epsilon:            # explore
                a = rnd.choice(list(MOVES))
            else:                                 # exploit
                a = max(MOVES, key=lambda m: Q[(s, m)])
            s2, reward, done = step(s, a)
            best_next = 0 if done else max(Q[(s2, m)] for m in MOVES)
            Q[(s, a)] += alpha * (reward + gamma * best_next - Q[(s, a)])
            s, total, n = s2, total + reward, n + 1
        totals.append(total)
    return Q, totals

if __name__ == "__main__":
    Q, totals = train()
    print("total reward, first 5 episodes:", totals[:5])
    print("total reward, last 5 episodes: ", totals[-5:])
    arrow = {"up": "^", "down": "v", "left": "<", "right": ">"}
    print("learned policy:")
    for r in range(ROWS):
        row = ""
        for c in range(COLS):
            if (r, c) == BASKET: row += " B"
            elif (r, c) in POND: row += " ~"
            else: row += " " + arrow[max(MOVES, key=lambda m: Q[((r, c), m)])]
        print("  " + row)
