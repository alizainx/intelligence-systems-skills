# Concept demo (Zig toolchain not required): explicit allocator injection + errdefer cleanup.
class Arena:
    def __init__(s, cap): s.cap, s.used, s.live = cap, 0, []
    def alloc(s, n):
        if s.used + n > s.cap: raise MemoryError("OutOfMemory")
        s.used += n; s.live.append(n); return n
    def free(s, n): s.used -= n; s.live.remove(n)
def build(a, sizes):
    got = []
    try:
        for n in sizes: got.append(a.alloc(n))
        return got
    except MemoryError:
        for n in reversed(got): a.free(n)     # errdefer: undo partial work
        raise
a = Arena(100)
assert build(a, [30, 30]) == [30, 30]
b = Arena(100)
try: build(b, [60, 60]); raise SystemExit("no OOM")
except MemoryError: pass
assert b.used == 0 and b.live == []             # failed build leaked nothing
print("OK")
