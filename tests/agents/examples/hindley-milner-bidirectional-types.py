def walk(t, s):
    while isinstance(t, str) and t.startswith("'") and t in s: t = s[t]
    return t
def occurs(v, t, s):
    t = walk(t, s)
    return t == v or (isinstance(t, tuple) and any(occurs(v, x, s) for x in t[1:]))
def unify(a, b, s):
    a, b = walk(a, s), walk(b, s)
    if a == b: return s
    if isinstance(a, str) and a.startswith("'"):
        if occurs(a, b, s): raise TypeError("occurs check")
        return {**s, a: b}
    if isinstance(b, str) and b.startswith("'"): return unify(b, a, s)
    if isinstance(a, tuple) and isinstance(b, tuple) and a[0] == b[0] and len(a) == len(b):
        for x, y in zip(a[1:], b[1:]): s = unify(x, y, s)
        return s
    raise TypeError(f"cannot unify {a} {b}")
s = unify(("fn", "'a", "int"), ("fn", "bool", "'b"), {})
assert walk("'a", s) == "bool" and walk("'b", s) == "int"
for bad in (("'a", ("fn", "'a", "int")), ("int", "bool")):
    try: unify(*bad, {}); raise SystemExit("accepted ill-typed unification")
    except TypeError: pass
print("OK")
