# Concept demo: design-by-contract (in/out contracts) + a table computed once ahead of use (CTFE analogue).
import functools
def contract(pre, post):
    def deco(f):
        @functools.wraps(f)
        def w(*a):
            assert pre(*a), "precondition"
            r = f(*a); assert post(r, *a), "postcondition"; return r
        return w
    return deco
@contract(lambda x: x >= 0, lambda r, x: r * r <= x < (r + 1) * (r + 1))
def isqrt(x):
    r = 0
    while (r + 1) * (r + 1) <= x: r += 1
    return r
assert [isqrt(i) for i in (0, 1, 15, 16, 99)] == [0, 1, 3, 4, 9]
try: isqrt(-1); raise SystemExit("precondition not enforced")
except AssertionError: pass
TABLE = tuple(i * i for i in range(16))
assert TABLE[15] == 225
print("OK")
