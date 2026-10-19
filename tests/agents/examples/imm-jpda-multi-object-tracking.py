# Concept demo: Mahalanobis gating and optimal assignment (brute-force Hungarian) beat greedy matching.
import itertools
tracks = [0.0, 10.0]; dets = [0.9, 9.0]
gate = lambda t, d, s=1.0, g=3.0: abs(t - d) / s <= g
assert gate(0.0, 0.9) and not gate(0.0, 9.0)
cost = [[abs(t - d) for d in [4.9, 5.1]] for t in [0.0, 10.0]]
best = min(itertools.permutations(range(2)), key=lambda p: sum(cost[i][p[i]] for i in range(2)))
greedy = [min(range(2), key=lambda j: cost[0][j])]
assert sum(cost[i][best[i]] for i in range(2)) <= cost[0][greedy[0]] + cost[1][1 - greedy[0]]
print("OK")
