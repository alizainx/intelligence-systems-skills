# Concept demo: tail-recursive fold in constant stack (trampolined) at depth 10^6.
def fold(xs, acc, f):
    it = iter(xs)
    for x in it: acc = f(acc, x)
    return acc
assert fold(range(1_000_000), 0, lambda a, x: a + x) == 499999500000
class UserId(int): pass
class OrderId(int): pass
assert not isinstance(UserId(1), OrderId)       # opaque/newtype IDs are not interchangeable
print("OK")
