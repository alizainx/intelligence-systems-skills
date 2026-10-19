# diamond CFG: entry->a,b ; a->join ; b->join
succ = {"entry": ["a", "b"], "a": ["join"], "b": ["join"], "join": []}
pred = {n: [m for m in succ if n in succ[m]] for n in succ}
nodes = list(succ)
dom = {n: set(nodes) for n in nodes}; dom["entry"] = {"entry"}
ch = True
while ch:
    ch = False
    for n in nodes[1:]:
        new = {n} | set.intersection(*(dom[p] for p in pred[n]))
        if new != dom[n]: dom[n], ch = new, True
idom = {n: max(dom[n] - {n}, key=lambda d: len(dom[d])) for n in nodes[1:]}
df = {n: set() for n in nodes}
for n in nodes:
    if len(pred[n]) >= 2:
        for p in pred[n]:
            r = p
            while r != idom[n]: df[r].add(n); r = idom[r]
assert df["a"] == {"join"} and df["b"] == {"join"} and df["entry"] == set()   # phi for a var assigned in a,b goes at join
print("OK")
