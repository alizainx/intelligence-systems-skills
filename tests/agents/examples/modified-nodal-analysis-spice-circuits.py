# 10V -- R1=1k -- n2 -- R2=3k -- gnd ; unknowns: v1, v2, i_src
def solve(A, b):
    n = len(b); M = [r[:] + [b[i]] for i, r in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c])); M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]; M[r] = [a - f * b for a, b in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]
g1, g2 = 1 / 1000, 1 / 3000
A = [[g1, -g1, 1], [-g1, g1 + g2, 0], [1, 0, 0]]
v1, v2, i = solve(A, [0, 0, 10])
assert abs(v2 - 7.5) < 1e-9 and abs(i + 0.0025) < 1e-12
print("OK")
