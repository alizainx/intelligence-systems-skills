# Concept demo: solve bit-vector constraints by enumeration; detect UNSAT.
def solve(pred, bits=8):
    return next((x for x in range(1 << bits) if pred(x)), None)
x = solve(lambda x: (x * 3 + 1) & 0xFF == 0x40 and x > 10)
assert x is not None and (x * 3 + 1) & 0xFF == 0x40
assert solve(lambda x: x & 1 == 1 and x % 2 == 0) is None         # contradictory path condition -> UNSAT
def path(inp):                                                     # concolic: the branch we want
    return "hit" if inp == 0x2A else "miss"
assert path(solve(lambda v: v ^ 0x15 == 0x3F)) == "hit"
print("OK")
