import math
def hat(w): return [[0, -w[2], w[1]], [w[2], 0, -w[0]], [-w[1], w[0], 0]]
def mm(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def exp_so3(w):
    t = math.sqrt(sum(x * x for x in w)); K = hat(w); I = [[1 if i == j else 0 for j in range(3)] for i in range(3)]
    if t < 1e-12: return I
    K2 = mm(K, K)
    return [[I[i][j] + math.sin(t) / t * K[i][j] + (1 - math.cos(t)) / t ** 2 * K2[i][j] for j in range(3)] for i in range(3)]
R = exp_so3([0.3, -0.5, 0.8])
RtR = mm([list(r) for r in zip(*R)], R)
assert all(abs(RtR[i][j] - (i == j)) < 1e-12 for i in range(3) for j in range(3))
det = (R[0][0] * (R[1][1] * R[2][2] - R[1][2] * R[2][1]) - R[0][1] * (R[1][0] * R[2][2] - R[1][2] * R[2][0]) + R[0][2] * (R[1][0] * R[2][1] - R[1][1] * R[2][0]))
assert abs(det - 1) < 1e-12
print("OK")
