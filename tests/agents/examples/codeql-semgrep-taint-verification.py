# Concept demo: source->sink taint propagation over assignments; sanitiser breaks the flow.
import ast
def tainted_sink(src):
    t, bad = set(), False
    for n in ast.walk(ast.parse(src)):
        if isinstance(n, ast.Assign):
            names = {x.id for x in ast.walk(n.value) if isinstance(x, ast.Name)}
            calls = {x.func.id for x in ast.walk(n.value) if isinstance(x, ast.Call) and isinstance(x.func, ast.Name)}
            if "source" in calls or (names & t and "sanitize" not in calls): t.add(n.targets[0].id)
        if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "sink":
            bad |= any(isinstance(a, ast.Name) and a.id in t for a in n.args)
    return bad
assert tainted_sink("a = source()\nb = a + 'x'\nsink(b)")
assert not tainted_sink("a = source()\nb = sanitize(a)\nsink(b)")
print("OK")
