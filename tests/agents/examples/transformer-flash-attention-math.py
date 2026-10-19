# Concept demo: online-softmax tiling equals the standard softmax(QK^T)V.
import math, random
r = random.Random(0); n, d = 12, 4
Q = [[r.gauss(0, 1) for _ in range(d)] for _ in range(n)]; K = [[r.gauss(0, 1) for _ in range(d)] for _ in range(n)]; V = [[r.gauss(0, 1) for _ in range(d)] for _ in range(n)]
dot = lambda a, b: sum(x * y for x, y in zip(a, b)) / math.sqrt(d)
def ref(i):
    s = [dot(Q[i], K[j]) for j in range(i + 1)]; m = max(s); e = [math.exp(x - m) for x in s]; z = sum(e)
    return [sum(e[j] * V[j][c] for j in range(i + 1)) / z for c in range(d)]
def flash(i, tile=4):
    m, l, acc = -1e30, 0.0, [0.0] * d
    for t in range(0, i + 1, tile):
        for j in range(t, min(t + tile, i + 1)):
            s = dot(Q[i], K[j]); mn = max(m, s); a = math.exp(m - mn); p = math.exp(s - mn)
            l = l * a + p; acc = [x * a + p * v for x, v in zip(acc, V[j])]; m = mn
    return [x / l for x in acc]
assert all(abs(a - b) < 1e-9 for i in range(n) for a, b in zip(ref(i), flash(i)))
print("OK")
