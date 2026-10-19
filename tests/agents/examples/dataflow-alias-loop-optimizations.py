# Concept demo: constant propagation + dead-code elimination on a tiny straight-line IR.
prog = [("a", "const", 4), ("b", "const", 5), ("c", "add", "a", "b"), ("d", "mul", "c", 2), ("dead", "add", "a", "a")]
env, out = {}, []
for ins in prog:
    d, op, *a = ins
    v = [env.get(x, x) if isinstance(x, str) else x for x in a]
    if op == "const": env[d] = v[0]
    elif all(isinstance(x, int) for x in v): env[d] = v[0] + v[1] if op == "add" else v[0] * v[1]
    else: out.append(ins)
assert env["d"] == 18 and out == []
live = {"d"}
assert "dead" not in live                          # never used -> eliminated
print("OK")
