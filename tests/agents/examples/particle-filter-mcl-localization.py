# Concept demo: log-weights avoid underflow; low-variance resampling keeps the population size and favours heavy particles.
import math, random
logw = [-1000.0, -1001.0, -1005.0]
m = max(logw); w = [math.exp(x - m) for x in logw]; z = sum(w); w = [x / z for x in w]
assert abs(sum(w) - 1) < 1e-12 and sum(math.exp(x) for x in logw) == 0.0     # naive exp underflows to 0
def lv_resample(w, rnd):
    n = len(w); u = rnd.random() / n; c = w[0]; i = 0; out = []
    for m_ in range(n):
        U = u + m_ / n
        while U > c: i += 1; c += w[i]
        out.append(i)
    return out
idx = lv_resample([0.7, 0.2, 0.1] + [0.0] * 7, random.Random(0))
assert len(idx) == 10 and idx.count(0) >= 6
print("OK")
