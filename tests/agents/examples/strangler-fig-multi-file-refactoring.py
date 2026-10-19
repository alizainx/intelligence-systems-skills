# Concept demo: golden-master pinning, then route through a seam to the new implementation with identical behaviour.
import random
def legacy(x): return sum(int(c) for c in str(abs(x))) * (1 if x >= 0 else -1)
def _digits(n):
    s = 0
    while n: s += n % 10; n //= 10
    return s
def new(x): return _digits(abs(x)) * (1 if x >= 0 else -1)
r = random.Random(0); inputs = [r.randint(-10**9, 10**9) for _ in range(5000)] + [0, 9, -9, 10]
golden = {x: legacy(x) for x in inputs}
assert all(new(x) == golden[x] for x in inputs)
route = {"new": True}
seam = lambda x: new(x) if route["new"] else legacy(x)
assert all(seam(x) == golden[x] for x in inputs[:100])
print("OK")
