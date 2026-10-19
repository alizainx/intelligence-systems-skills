# Concept demo: induction = base case + step; check both for sum of first n odd numbers = n^2; contradiction: no rational sqrt(2).
P = lambda n: sum(2 * i + 1 for i in range(n)) == n * n
assert P(0)
assert all((not P(n)) or P(n + 1) for n in range(500))       # step: P(n) => P(n+1)
assert all(p * p != 2 * q * q for p in range(1, 400) for q in range(1, 400))
print("OK")
