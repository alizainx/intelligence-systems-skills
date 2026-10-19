# Concept demo: thrust vector from desired acceleration; rotation matrices stay in SO(3) under exponential-map updates.
import math
m, g = 1.2, 9.81
F = lambda a: (m * a[0], m * a[1], m * (a[2] + g))
f = F((0, 0, 0)); assert abs(math.sqrt(sum(c * c for c in f)) - m * g) < 1e-12     # hover thrust
def hat(w): return [[0, -w[2], w[1]], [w[2], 0, -w[0]], [-w[1], w[0], 0]]
def mm(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
R = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]; w = (0.3, -0.2, 0.5)
for _ in range(1000):
    K = hat(w); step = [[(1 if i == j else 0) + 0.001 * K[i][j] + 0.5e-6 * mm(K, K)[i][j] for j in range(3)] for i in range(3)]
    R = mm(R, step)
RtR = mm([list(c) for c in zip(*R)], R)
assert all(abs(RtR[i][j] - (i == j)) < 1e-6 for i in range(3) for j in range(3))
print("OK")
