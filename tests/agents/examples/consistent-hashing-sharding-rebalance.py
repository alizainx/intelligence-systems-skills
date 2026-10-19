import bisect, hashlib
def h(s): return int(hashlib.sha256(s.encode()).hexdigest(), 16)
def ring(nodes, v=200): return sorted((h(f"{n}#{i}"), n) for n in nodes for i in range(v))
def owner(r, k):
    i = bisect.bisect(r, (h(k), "")) % len(r)
    return r[i][1]
keys = [f"key{i}" for i in range(5000)]
r4 = ring(list("abcd")); r5 = ring(list("abcde"))
moved = sum(owner(r4, k) != owner(r5, k) for k in keys) / len(keys)
assert 0.1 < moved < 0.3, moved           # ~1/5 moves, not a full reshuffle
assert all(owner(r5, k) == "e" for k in keys if owner(r4, k) != owner(r5, k))
print("OK")
