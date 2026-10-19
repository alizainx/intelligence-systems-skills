# Concept demo: 1-D pose graph with odometry drift and a loop closure -- least squares redistributes the error.
# unknowns x1..x3 (x0 fixed=0). odometry says each step is 1.1, loop closure says x3 = 3.0.
# Gauss-Newton on a linear system == normal equations (solved by plain elimination).
rows = [([1, 0, 0], 1.1), ([-1, 1, 0], 1.1), ([0, -1, 1], 1.1), ([0, 0, 1], 3.0)]
w = [1, 1, 1, 10]
A = [[sum(w[k] * rows[k][0][i] * rows[k][0][j] for k in range(4)) for j in range(3)] for i in range(3)]
b = [sum(w[k] * rows[k][0][i] * rows[k][1] for k in range(4)) for i in range(3)]
for c in range(3):
    for r in range(3):
        if r != c:
            f = A[r][c] / A[c][c]; A[r] = [x - f * y for x, y in zip(A[r], A[c])]; b[r] -= f * b[c]
x = [b[i] / A[i][i] for i in range(3)]
assert abs(x[2] - 3.0) < 0.1 and x[2] < 3.3 and x[0] < 1.1   # drift (3.3) pulled toward the loop-closure measurement
print("OK")
