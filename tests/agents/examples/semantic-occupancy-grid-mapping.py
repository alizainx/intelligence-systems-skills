# Concept demo: log-odds occupancy update is additive, order-independent, and clamped.
import math
l_occ, l_free, lo, hi = math.log(0.7 / 0.3), math.log(0.3 / 0.7), -5, 5
upd = lambda l, m: max(lo, min(hi, l + m))
seq1 = [l_occ, l_occ, l_free, l_occ]; seq2 = [l_free, l_occ, l_occ, l_occ]
a = b = 0.0
for m in seq1: a += m
for m in seq2: b += m
assert abs(a - b) < 1e-12
l = 0.0
for _ in range(100): l = upd(l, l_occ)
assert l == hi and 1 / (1 + math.exp(-l)) < 1
print("OK")
