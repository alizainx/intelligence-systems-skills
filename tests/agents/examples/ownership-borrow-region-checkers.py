# Concept demo: aliasability XOR mutability over lifetime intervals.
def check(borrows):                               # (kind, start, end) on one place
    for i, (k1, s1, e1) in enumerate(borrows):
        for k2, s2, e2 in borrows[i + 1:]:
            if s1 < e2 and s2 < e1 and "mut" in (k1, k2): return False
    return True
assert check([("shared", 0, 5), ("shared", 2, 6)])
assert not check([("mut", 0, 5), ("shared", 3, 6)])
assert check([("mut", 0, 3), ("shared", 3, 6)])   # NLL: last use ended before the next borrow
print("OK")
