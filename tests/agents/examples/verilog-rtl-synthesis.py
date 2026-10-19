# Concept demo: non-blocking (<=) samples every RHS before any update; blocking (=) does not.
a, b = 1, 2
na, nb = b, a                                   # a <= b; b <= a
a, b = na, nb
assert (a, b) == (2, 1)                         # clean swap
a, b = 1, 2
a = b; b = a                                    # blocking: second read sees the new a
assert (a, b) == (2, 2)
print("OK")
