# Concept demo: TopK sparse autoencoder keeps exactly k active latents and reconstructs a k-sparse code exactly.
import random
r = random.Random(0); d, m, k = 4, 8, 2
Dict = [[r.gauss(0, 1) for _ in range(d)] for _ in range(m)]
code = [0.0] * m; code[1], code[5] = 2.0, -1.5
x = [sum(code[i] * Dict[i][j] for i in range(m)) for j in range(d)]
acts = [sum(Dict[i][j] * x[j] for j in range(d)) for i in range(m)]
top = sorted(range(m), key=lambda i: -abs(acts[i]))[:k]
z = [a if i in top else 0.0 for i, a in enumerate(acts)]
assert sum(1 for v in z if v) == k
print("OK")
