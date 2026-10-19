# Concept demo: verifier-style range tracking rejects an unbounded map index.
def verify(prog):
    lo, hi = None, None
    for op, *a in prog:
        if op == "load_unknown": lo, hi = 0, 2**32 - 1
        elif op == "and": hi = min(hi, a[0])
        elif op == "index" and not (hi is not None and hi < a[0]): return False
    return True
assert verify([("load_unknown",), ("and", 15), ("index", 16)])
assert not verify([("load_unknown",), ("index", 16)])
print("OK")
