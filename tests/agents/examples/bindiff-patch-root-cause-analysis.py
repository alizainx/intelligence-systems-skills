# Concept demo: match functions across two builds by CFG shape; the changed one is the patch site.
v1 = {"f": ["cmp", "jle", "add", "ret"], "g": ["mov", "ret"]}
v2 = {"f": ["cmp", "jle", "add", "ret"], "g": ["cmp", "ja", "mov", "ret"]}
jac = lambda a, b: len(set(a) & set(b)) / len(set(a) | set(b))
sim = {k: jac(v1[k], v2[k]) for k in v1}
assert sim["f"] == 1.0 and sim["g"] < 1.0
assert [k for k, s in sim.items() if s < 1.0] == ["g"]           # new bounds check added in g
print("OK")
