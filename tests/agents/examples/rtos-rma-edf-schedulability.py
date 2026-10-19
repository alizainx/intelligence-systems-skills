# Concept demo: response-time analysis fixed point vs Liu-Layland bound, and EDF U<=1.
import math
tasks = [(1, 4), (2, 6), (3, 13)]                         # (C, T) rate-monotonic order
def rta(i):
    c, t = tasks[i]; r = c
    while True:
        n = c + sum(math.ceil(r / tj) * cj for cj, tj in tasks[:i])
        if n == r: return r
        if n > t: return None
        r = n
assert [rta(i) for i in range(3)] == [1, 3, 10]
U = sum(c / t for c, t in tasks)
assert U <= 3 * (2 ** (1 / 3) - 1) + 1e-9 or all(rta(i) for i in range(3))
assert U <= 1
print("OK")
