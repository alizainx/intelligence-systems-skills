# Concept demo: gradient boosting with depth-1 stumps drives squared error down monotonically.
xs = [i / 20 for i in range(100)]; ys = [x * x for x in xs]
pred = [sum(ys) / len(ys)] * len(xs); prev = float("inf")
mse0 = sum((y - pred[0]) ** 2 for y in ys) / len(ys)
for _ in range(40):
    res = [y - p for y, p in zip(ys, pred)]
    best = min(((sum((r - (sum(res[:k]) / k if i < k else sum(res[k:]) / (len(res) - k))) ** 2 for i, r in enumerate(res)), k) for k in range(5, 95)))
    k = best[1]; lm, rm = sum(res[:k]) / k, sum(res[k:]) / (len(res) - k)
    pred = [p + 0.3 * (lm if i < k else rm) for i, p in enumerate(pred)]
    mse = sum((y - p) ** 2 for y, p in zip(ys, pred)) / len(ys)
    assert mse <= prev + 1e-12; prev = mse
assert prev < 0.01 * mse0
print("OK")
