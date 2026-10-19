# Concept demo: mean-aggregation message passing is permutation-equivariant; over-smoothing drives features together.
import random
r = random.Random(3); n = 6
edges = [(i, (i + 1) % n) for i in range(n)] + [(0, 3)]
adj = {i: set() for i in range(n)}
for a, b in edges: adj[a].add(b); adj[b].add(a)
def layer(h): return [(h[i] + sum(h[j] for j in adj[i])) / (1 + len(adj[i])) for i in range(n)]
h = [r.random() for _ in range(n)]
perm = [3, 0, 5, 1, 4, 2]; inv = {p: i for i, p in enumerate(perm)}
adj2 = {perm[i]: {perm[j] for j in adj[i]} for i in adj}
h2 = [0] * n
for i in range(n): h2[perm[i]] = h[i]
out1 = layer(h); adj_bak = adj; adj = adj2; out2 = layer(h2); adj = adj_bak
assert all(abs(out1[i] - out2[perm[i]]) < 1e-12 for i in range(n))
x = h
for _ in range(60): x = layer(x)
assert max(x) - min(x) < 1e-6
print("OK")
