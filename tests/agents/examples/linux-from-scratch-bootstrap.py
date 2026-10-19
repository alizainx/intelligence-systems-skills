# Concept demo: bootstrap stages form a DAG; a topological order exists and puts binutils first.
deps = {"binutils1": [], "gcc1": ["binutils1"], "headers": [], "glibc": ["gcc1", "headers"], "gcc2": ["glibc"], "binutils2": ["gcc2"]}
order, seen = [], set()
def visit(n, stack=()):
    assert n not in stack, "cycle"
    if n in seen: return
    for d in deps[n]: visit(d, stack + (n,))
    seen.add(n); order.append(n)
for n in deps: visit(n)
assert order.index("binutils1") < order.index("gcc1") < order.index("glibc") < order.index("gcc2")
print("OK")
