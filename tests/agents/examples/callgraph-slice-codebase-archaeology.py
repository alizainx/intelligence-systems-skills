# Concept demo: build a call graph with ast and slice the functions reachable from an entry point.
import ast
src = "def main():\n    a()\ndef a():\n    b()\ndef b():\n    pass\ndef dead():\n    b()\n"
tree = ast.parse(src); g = {}
for fn in [n for n in tree.body if isinstance(n, ast.FunctionDef)]:
    g[fn.name] = {c.func.id for c in ast.walk(fn) if isinstance(c, ast.Call) and isinstance(c.func, ast.Name)}
reach, stack = set(), ["main"]
while stack:
    f = stack.pop()
    if f not in reach: reach.add(f); stack += list(g[f])
assert reach == {"main", "a", "b"} and set(g) - reach == {"dead"}
print("OK")
