# Concept demo: frozen values cannot be mutated; monomorphic call sites keep one receiver class.
s = "literal"
fs = frozenset(s)
try: fs.add("x"); raise SystemExit("frozen set mutated")
except AttributeError: pass
t = tuple([1, 2, 3])
try: t[0] = 9; raise SystemExit("tuple mutated")
except TypeError: pass
calls = [type(x) for x in (1, 2, 3)]
assert len(set(calls)) == 1
print("OK")
