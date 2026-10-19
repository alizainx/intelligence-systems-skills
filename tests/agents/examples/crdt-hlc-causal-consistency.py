import random
def merge(a, b): return {k: max(a.get(k, 0), b.get(k, 0)) for k in a.keys() | b.keys()}  # G-Counter
rnd = random.Random(7)
mk = lambda: {i: rnd.randrange(10) for i in range(3)}
for _ in range(200):
    a, b, c = mk(), mk(), mk()
    assert merge(a, b) == merge(b, a)
    assert merge(merge(a, b), c) == merge(a, merge(b, c))
    assert merge(a, a) == a
class HLC:
    def __init__(s): s.l = s.c = 0
    def tick(s, wall, recv=None):
        l = max(s.l, wall, recv[0] if recv else 0)
        s.c = s.c + 1 if l == s.l else (recv[1] + 1 if recv and l == recv[0] else 0)
        s.l = l
        return (s.l, s.c)
h = HLC(); t1 = h.tick(100); t2 = h.tick(90); t3 = h.tick(100, (120, 4))
assert t1 < t2 < t3  # monotonic even if the wall clock steps back
print("OK")
