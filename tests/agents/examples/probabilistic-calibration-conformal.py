# Concept demo: split conformal prediction covers >= 1-alpha on exchangeable data; ECE of a calibrated model is small.
import random
r = random.Random(0); alpha = 0.1
draw = lambda: r.gauss(0, 1)
cal = sorted(abs(draw()) for _ in range(999)); q = cal[int((1 - alpha) * 1000) - 1]
cover = sum(abs(draw()) <= q for _ in range(20000)) / 20000
assert cover >= 1 - alpha - 0.01
ps = [r.random() for _ in range(20000)]; ys = [r.random() < p for p in ps]
bins = [[] for _ in range(10)]
for p, y in zip(ps, ys): bins[min(int(p * 10), 9)].append((p, y))
ece = sum(len(b) / len(ps) * abs(sum(p for p, _ in b) / len(b) - sum(y for _, y in b) / len(b)) for b in bins)
assert ece < 0.02
print("OK")
