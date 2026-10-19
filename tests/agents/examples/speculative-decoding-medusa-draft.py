# Concept demo: speculative sampling is lossless -- accepted+resampled tokens follow the target distribution.
import random
r = random.Random(0); p = [0.6, 0.3, 0.1]; q = [0.2, 0.5, 0.3]      # target p, draft q
def sample(d): u = r.random(); c = 0; i = 0
def draw(d):
    u, c = r.random(), 0.0
    for i, x in enumerate(d):
        c += x
        if u < c: return i
    return len(d) - 1
counts = [0] * 3; N = 60000
for _ in range(N):
    x = draw(q)
    if r.random() < min(1, p[x] / q[x]): counts[x] += 1; continue
    resid = [max(0, a - b) for a, b in zip(p, q)]; z = sum(resid)
    counts[draw([v / z for v in resid])] += 1
assert all(abs(c / N - pi) < 0.01 for c, pi in zip(counts, p))
print("OK")
