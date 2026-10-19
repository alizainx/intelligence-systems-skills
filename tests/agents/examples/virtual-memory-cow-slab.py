# Concept demo: buddy allocator splits on alloc and coalesces on free; CoW copies only on first write.
class Buddy:
    def __init__(s, order): s.max, s.free = order, {o: set() for o in range(order + 1)}; s.free[order].add(0)
    def alloc(s, o):
        k = next(k for k in range(o, s.max + 1) if s.free[k])
        a = s.free[k].pop()
        while k > o: k -= 1; s.free[k].add(a + (1 << k))
        return a
    def release(s, a, o):
        while o < s.max and (a ^ (1 << o)) in s.free[o]:
            s.free[o].remove(a ^ (1 << o)); a = min(a, a ^ (1 << o)); o += 1
        s.free[o].add(a)
b = Buddy(4); x = b.alloc(0); y = b.alloc(0); b.release(x, 0); b.release(y, 0)
assert b.free[4] == {0} and all(not b.free[k] for k in range(4))
class Page:
    def __init__(s, d): s.d, s.ref = d, 1
p = Page(b"a"); child = p; p.ref += 1
if child.ref > 1: child.ref -= 1; child = Page(p.d)       # write fault -> private copy
assert child is not p and p.ref == 1
print("OK")
