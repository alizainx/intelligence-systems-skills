# Concept demo: CLP(FD)-style N-queens by constraint propagation/backtracking: 6 queens has 4 solutions.
def solve(n, cols=()):
    if len(cols) == n: return 1
    return sum(solve(n, cols + (c,)) for c in range(n)
               if all(c != x and abs(c - x) != len(cols) - i for i, x in enumerate(cols)))
assert solve(6) == 4 and solve(8) == 92
print("OK")
