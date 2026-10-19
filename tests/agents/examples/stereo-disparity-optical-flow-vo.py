# Concept demo: depth Z = f*B/d and its error grows as Z^2 for a fixed disparity error.
f, B = 700.0, 0.12
Z = lambda d: f * B / d
assert abs(Z(21.0) - 4.0) < 1e-12
dz = lambda z, dd=0.25: abs(Z(f * B / z - dd) - z)
assert dz(20) / dz(10) > 3.5                       # ~quadratic growth with range
# 1-D block matching recovers a known shift
L = [0, 0, 1, 5, 9, 5, 1, 0, 0, 0]; Rr = L[2:] + [0, 0]
best = min(range(0, 5), key=lambda s: sum((L[i] - (Rr[i - s] if 0 <= i - s < len(Rr) else 0)) ** 2 for i in range(len(L))))
assert best == 2
print("OK")
