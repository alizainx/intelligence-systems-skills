import math
def chol(A):
    n = len(A); L = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            s = A[i][j] - sum(L[i][k] * L[j][k] for k in range(j))
            if i == j:
                if s <= 0: raise ValueError("not SPD")
                L[i][j] = math.sqrt(s)
            else: L[i][j] = s / L[j][j]
    return L
A = [[4, 2, 0], [2, 5, 1], [0, 1, 3]]
L = chol(A)
for i in range(3):
    for j in range(3):
        assert abs(sum(L[i][k] * L[j][k] for k in range(3)) - A[i][j]) < 1e-12
try: chol([[1, 2], [2, 1]]); raise SystemExit("accepted indefinite matrix")
except ValueError: pass
print("OK")
