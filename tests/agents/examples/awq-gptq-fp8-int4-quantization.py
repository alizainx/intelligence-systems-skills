# Concept demo: group-wise symmetric int4 quantisation error bounded by scale/2; an outlier inflates plain scaling.
import random
r = random.Random(0); w = [r.gauss(0, 1) for _ in range(256)]
def quant(w, bits=4, group=64):
    qmax = 2 ** (bits - 1) - 1; out = []
    for g in range(0, len(w), group):
        blk = w[g:g + group]; s = max(abs(x) for x in blk) / qmax
        out += [(max(-qmax - 1, min(qmax, round(x / s))), s) for x in blk]
    return out
q = quant(w)
assert all(abs(x - qi * s) <= s / 2 + 1e-12 for x, (qi, s) in zip(w, q))
w2 = w[:]; w2[0] = 100.0
e1 = sum(abs(x - qi * s) for x, (qi, s) in zip(w2[1:64], quant(w2)[1:64]))
e2 = sum(abs(x - qi * s) for x, (qi, s) in zip(w[1:64], q[1:64]))
assert e1 > 5 * e2                                 # outlier in a group wrecks neighbours -> motivates AWQ/group scaling
print("OK")
