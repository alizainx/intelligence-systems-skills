# Concept demo: NVMe completion queue -- an entry is new only if its phase bit equals the expected phase.
DEPTH = 4
cq = [(0, None)] * DEPTH; head, phase = 0, 1
def post(slot, ph, v): cq[slot] = (ph, v)
for i in range(DEPTH): post(i, 1, i)
seen = []
for _ in range(DEPTH):
    ph, v = cq[head]
    assert ph == phase; seen.append(v); head = (head + 1) % DEPTH
    if head == 0: phase ^= 1
assert seen == [0, 1, 2, 3] and phase == 0 and cq[head][0] != phase   # stale entries are not re-consumed
print("OK")
