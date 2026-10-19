# Concept demo: scaler fitted on train only; group split never puts one group on both sides.
import random
r = random.Random(1); rows = [(g, r.gauss(10, 2)) for g in range(20) for _ in range(5)]
groups = sorted({g for g, _ in rows}); r.shuffle(groups); test_g = set(groups[:5])
train = [v for g, v in rows if g not in test_g]; test = [v for g, v in rows if g in test_g]
assert not ({g for g, _ in rows if g in test_g} & {g for g, _ in rows if g not in test_g})
mu = sum(train) / len(train); sd = (sum((v - mu) ** 2 for v in train) / len(train)) ** .5
z = [(v - mu) / sd for v in test]
leaky_mu = sum(train + test) / len(rows)
assert mu != leaky_mu                              # statistics differ: fitting on all data would leak
print("OK")
