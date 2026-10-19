# Concept demo: Mixed Boolean-Arithmetic identities and an opaque predicate, proven over all 8-bit inputs.
M = 0xFF
assert all(((x ^ y) + 2 * (x & y)) & M == (x + y) & M for x in range(256) for y in range(256))
assert all(((x | y) + (x & y)) & M == (x + y) & M for x in range(256) for y in range(256))
assert all((x * (x + 1)) % 2 == 0 for x in range(10000))          # opaque predicate: always true
print("OK")
