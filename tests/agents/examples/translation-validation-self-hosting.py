# Concept demo: validate an optimisation by exhausting the 8-bit input space (a stand-in for an SMT query).
src = lambda x: (x * 2) & 0xFF
opt = lambda x: (x << 1) & 0xFF
assert all(src(x) == opt(x) for x in range(256))
bad = lambda x: (x << 1)                          # forgot the wrap -> miscompile
assert any(src(x) != bad(x) for x in range(256))
print("OK")
