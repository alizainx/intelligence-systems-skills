# Concept demo: RRT* rewiring never increases path cost; informed ellipse bounds the useful sampling region.
import math, random
r = random.Random(4); start, goal = (0.0, 0.0), (9.0, 9.0)
d = math.dist; nodes = [start]; par = {0: None}; cost = {0: 0.0}
for _ in range(400):
    q = (r.uniform(0, 10), r.uniform(0, 10)); i = min(range(len(nodes)), key=lambda j: d(nodes[j], q))
    n = nodes[i]; L = d(n, q); q = (n[0] + (q[0] - n[0]) * min(1, 1 / L), n[1] + (q[1] - n[1]) * min(1, 1 / L)) if L else q
    near = [j for j in range(len(nodes)) if d(nodes[j], q) < 2.0]
    p = min(near, key=lambda j: cost[j] + d(nodes[j], q)); nodes.append(q); k = len(nodes) - 1; par[k] = p; cost[k] = cost[p] + d(nodes[p], q)
    for j in near:
        if cost[k] + d(q, nodes[j]) < cost[j] - 1e-12: par[j] = k; cost[j] = cost[k] + d(q, nodes[j])
best = min((cost[j] + d(nodes[j], goal) for j in range(len(nodes)) if d(nodes[j], goal) < 3), default=None)
assert best is not None and best >= d(start, goal) - 1e-9
c_best = best
ell = lambda x: d(start, x) + d(x, goal) <= c_best
assert ell((4.5, 4.5)) and not ell((0.0, 9.9)) and c_best < 18.9
print("OK")
