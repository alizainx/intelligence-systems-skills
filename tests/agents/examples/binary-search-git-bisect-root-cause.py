import math
for n, bad in ((1000, 637), (1, 0), (2, 1), (999, 0)):
    lo, hi, steps = 0, n - 1, 0               # find first bad commit; commits >= bad fail
    while lo < hi:
        mid = (lo + hi) // 2; steps += 1
        if mid >= bad: hi = mid
        else: lo = mid + 1
    assert lo == bad and steps <= math.ceil(math.log2(n))
print("OK")
