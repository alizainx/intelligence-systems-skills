# Concept demo: AoS vs #soa give identical results; SoA scans one contiguous column.
from array import array
n = 1000
aos = [(i, i * 2.0, i * 3.0) for i in range(n)]
xs, ys, zs = array("d", (p[0] for p in aos)), array("d", (p[1] for p in aos)), array("d", (p[2] for p in aos))
assert sum(p[1] for p in aos) == sum(ys)
assert ys.itemsize * len(ys) == 8 * n and memoryview(ys).contiguous
print("OK")
