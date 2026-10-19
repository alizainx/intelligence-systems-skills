# Concept demo: deterministic simulation -- same seed, same fault schedule; a partition leaves at most one side with quorum.
import random
def run(seed):
    r = random.Random(seed); return [r.choice(["partition", "heal", "kill", "clock_skew"]) for _ in range(20)]
assert run(42) == run(42) and run(42) != run(43)
nodes = 5; part = {0, 1}; other = set(range(nodes)) - part; q = nodes // 2 + 1
assert not (len(part) >= q and len(other) >= q) and (len(other) >= q)
print("OK")
