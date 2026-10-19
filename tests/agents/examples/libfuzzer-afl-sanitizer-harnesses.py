# Concept demo: a coverage-guided mutation loop finds a magic-prefix bug that blind random input does not.
import random
def target(d, cov):
    cov.add(0)
    if len(d) > 0 and d[0] == ord("F"): cov.add(1)
    if len(d) > 1 and d[:2] == b"FU": cov.add(2)
    if len(d) > 2 and d[:3] == b"FUZ": cov.add(3)
    if d[:4] == b"FUZZ": raise RuntimeError("bug")
r = random.Random(0); corpus = [b"AAAA"]; seen = set(); crashed = False
for _ in range(20000):
    d = bytearray(r.choice(corpus)); d[r.randrange(len(d))] = r.randrange(256); d = bytes(d)
    cov = set()
    try: target(d, cov)
    except RuntimeError: crashed = True; break
    if not cov <= seen: seen |= cov; corpus.append(d)
assert crashed
print("OK")
