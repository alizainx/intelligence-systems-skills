# Concept demo: compensated (Kahan) summation beats naive summation; vector op == loop.
import math
xs = [0.1] * 1_000_000
def kahan(v):
    s = c = 0.0
    for x in v:
        y = x - c; t = s + y; c = (t - s) - y; s = t
    return s
exact = math.fsum(xs)
assert abs(kahan(xs) - exact) < abs(sum(xs) - exact) or abs(kahan(xs) - exact) < 1e-9
assert [x * 2 for x in xs[:5]] == list(map(lambda x: x * 2, xs[:5]))
print("OK")
