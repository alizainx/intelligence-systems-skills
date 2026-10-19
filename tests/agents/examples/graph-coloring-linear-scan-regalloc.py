import random
r = random.Random(5); n = 30
adj = {i: set() for i in range(n)}
for _ in range(60):
    a, b = r.sample(range(n), 2); adj[a].add(b); adj[b].add(a)
order = sorted(adj, key=lambda v: -len(adj[v])); col = {}
for v in order:
    used = {col[u] for u in adj[v] if u in col}
    col[v] = next(c for c in range(n) if c not in used)
assert all(col[a] != col[b] for a in adj for b in adj[a])
assert max(col.values()) + 1 <= max(len(a) for a in adj.values()) + 1     # greedy bound: Δ+1 colours
print("OK")
