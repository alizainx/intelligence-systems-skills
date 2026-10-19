# Concept demo: numeric_std unsigned wraps modulo 2**N; saturating counter never wraps.
N = 4
wrap = lambda v: v % (1 << N)
assert wrap(15 + 1) == 0
sat = lambda v: min(v, (1 << N) - 1)
c = 0
for _ in range(100): c = sat(c + 1)
assert c == 15
print("OK")
