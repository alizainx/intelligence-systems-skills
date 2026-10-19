# Concept demo: memory-map sanity (sorted, non-overlapping) and HHDM virt = phys + offset.
HHDM = 0xFFFF800000000000
mmap = [(0x0, 0x9F000), (0x100000, 0x7FF00000), (0x80000000, 0x1000)]
def sane(m):
    return all(a[0] + a[1] <= b[0] for a, b in zip(m, m[1:])) and all(s > 0 for _, s in m)
assert sane(mmap) and not sane([(0, 0x2000), (0x1000, 0x1000)])
phys = 0x123000
assert (phys + HHDM) - HHDM == phys and (phys + HHDM) >> 47 == 0x1FFFF
print("OK")
