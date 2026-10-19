# Concept demo: verify tensor shapes of softmax(QK^T/sqrt(d))V symbolically before writing kernels; rows sum to 1.
import math
shape_mm = lambda a, b: (a[0], b[1]) if a[1] == b[0] else (_ for _ in ()).throw(ValueError(f"{a}x{b}"))
n, d, dv = 7, 16, 32
scores = shape_mm((n, d), (d, n)); out = shape_mm(scores, (n, dv))
assert scores == (n, n) and out == (n, dv)
try: shape_mm((n, d), (n, d)); raise SystemExit("shape bug not caught")
except ValueError: pass
row = [0.3, -1.2, 2.0]; e = [math.exp(x - max(row)) for x in row]
assert abs(sum(x / sum(e) for x in e) - 1) < 1e-12
print("OK")
