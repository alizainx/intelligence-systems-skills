# Concept demo: unbiased pass@k estimator and n-gram overlap contamination detection.
from math import comb
def pass_at_k(n, c, k): return 1.0 if n - c < k else 1 - comb(n - c, k) / comb(n, k)
assert pass_at_k(10, 0, 1) == 0 and pass_at_k(10, 10, 5) == 1 and abs(pass_at_k(10, 3, 1) - 0.3) < 1e-12
grams = lambda s, n=4: {tuple(s.split()[i:i + n]) for i in range(len(s.split()) - n + 1)}
train = "the quick brown fox jumps over the lazy dog today"
leaked, clean = "quick brown fox jumps over", "an entirely unrelated sentence about kernels"
assert grams(leaked) & grams(train) and not grams(clean) & grams(train)
print("OK")
