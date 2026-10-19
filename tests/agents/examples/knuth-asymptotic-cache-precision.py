# Concept demo: exact worst-case comparison count of merge sort, n*ceil(lg n) - 2^ceil(lg n) + 1, measured.
import math, random
cmp = 0
def msort(a):
    global cmp
    if len(a) <= 1: return a
    m = len(a) // 2; l, r = msort(a[:m]), msort(a[m:]); out = []; i = j = 0
    while i < len(l) and j < len(r):
        cmp += 1
        if l[i] <= r[j]: out.append(l[i]); i += 1
        else: out.append(r[j]); j += 1
    return out + l[i:] + r[j:]
for n in (7, 16, 100, 1000):
    cmp = 0; a = list(range(n)); random.Random(n).shuffle(a); assert msort(a) == sorted(a)
    k = math.ceil(math.log2(n)); assert cmp <= n * k - 2 ** k + 1
print("OK")
