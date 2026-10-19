# Concept demo: block-table KV allocation -- sequences grow on demand, free returns blocks, no fragmentation leak.
BLOCK = 16
class Pool:
    def __init__(s, n): s.free = list(range(n)); s.table = {}
    def append(s, seq, ntok):
        blocks = s.table.setdefault(seq, [])
        while len(blocks) * BLOCK < ntok:
            if not s.free: raise MemoryError("evict")
            blocks.append(s.free.pop())
    def release(s, seq): s.free += s.table.pop(seq, [])
p = Pool(8); p.append("a", 40); p.append("b", 16)
assert len(p.table["a"]) == 3 and len(p.table["b"]) == 1 and len(p.free) == 4
p.release("a"); p.append("c", 64)
assert len(p.free) == 3 and len(set(p.table["b"] + p.table["c"])) == 5
print("OK")
