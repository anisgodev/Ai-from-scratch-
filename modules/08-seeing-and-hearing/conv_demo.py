# Convolution and max pooling by hand, in plain Python.
image = [[0, 0, 0, 10, 10, 10]] * 6   # dark left half, bright right half

edge = [[-1, 0, 1],                   # vertical edge filter
        [-1, 0, 1],
        [-1, 0, 1]]

def convolve(img, f):
    n, k = len(img), len(f)
    out = []
    for r in range(n - k + 1):            # slide down
        row = []
        for c in range(n - k + 1):        # slide right
            total = 0
            for i in range(k):            # multiply and add
                for j in range(k):
                    total += img[r + i][c + j] * f[i][j]
            row.append(total)
        out.append(row)
    return out

def relu(m):
    return [[max(0, v) for v in row] for row in m]

def max_pool(m):                          # 2x2 blocks, stride 2
    return [[max(m[r][c], m[r][c + 1], m[r + 1][c], m[r + 1][c + 1])
             for c in range(0, len(m[0]) - 1, 2)]
            for r in range(0, len(m) - 1, 2)]

fmap = relu(convolve(image, edge))
print("feature map (4x4):")
for row in fmap:
    print("  ", row)
print("after 2x2 max pooling:")
for row in max_pool(fmap):
    print("  ", row)
