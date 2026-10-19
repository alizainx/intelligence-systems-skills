# Concept demo: top-k routing with capacity factor drops overflow tokens; aux loss is minimal when balanced.
import random
r = random.Random(0); E_, T, cap = 4, 400, 130
logits = [[r.gauss(0, 1) for _ in range(E_)] for _ in range(T)]
load = [0] * E_; dropped = 0
for row in logits:
    e = max(range(E_), key=row.__getitem__)
    if load[e] < cap: load[e] += 1
    else: dropped += 1
assert max(load) <= cap and sum(load) + dropped == T
aux = lambda f: E_ * sum(x * x for x in f)          # sum f_i * P_i with P=f
assert aux([.25] * 4) < aux([.7, .1, .1, .1])
print("OK")
