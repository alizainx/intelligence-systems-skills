# Concept demo: fused RMSNorm+scale equals the unfused composition; fusion removes an intermediate round trip.
import math, random
r = random.Random(0); x = [r.gauss(0, 1) for _ in range(64)]; g = [r.random() for _ in range(64)]
eps = 1e-6
unfused_inter = [v / math.sqrt(sum(a * a for a in x) / 64 + eps) for v in x]
unfused = [a * b for a, b in zip(unfused_inter, g)]
inv = 1 / math.sqrt(sum(a * a for a in x) / 64 + eps)
fused = [v * inv * w for v, w in zip(x, g)]
assert all(abs(a - b) < 1e-12 for a, b in zip(unfused, fused))
print("OK")
