# Concept demo: tiling preserves semantics; GCD test proves a[2i] / a[2i+1] never alias.
import math, random
r = random.Random(2); n = 12
A = [[r.randint(-3, 3) for _ in range(n)] for _ in range(n)]; B = [[r.randint(-3, 3) for _ in range(n)] for _ in range(n)]
naive = [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
T = 4; tiled = [[0] * n for _ in range(n)]
for ii in range(0, n, T):
    for jj in range(0, n, T):
        for kk in range(0, n, T):
            for i in range(ii, ii + T):
                for j in range(jj, jj + T):
                    for k in range(kk, kk + T): tiled[i][j] += A[i][k] * B[k][j]
assert naive == tiled
dep_possible = lambda a1, c1, a2, c2: (c2 - c1) % math.gcd(a1, a2) == 0   # a1*i + c1 == a2*j + c2
assert not dep_possible(2, 0, 2, 1)
print("OK")
