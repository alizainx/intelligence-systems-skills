# Concept demo: 20 null tests at alpha=.05 give ~64% chance of a false positive; Bonferroni/BH control it.
alpha, m = 0.05, 20
assert abs((1 - (1 - alpha) ** m) - 0.6415) < 1e-3
bonf = lambda ps: [p < alpha / len(ps) for p in ps]
def bh(ps, q=0.05):
    idx = sorted(range(len(ps)), key=ps.__getitem__); k = 0
    for rank, i in enumerate(idx, 1):
        if ps[i] <= q * rank / len(ps): k = rank
    keep = set(idx[:k]); return [i in keep for i in range(len(ps))]
ps = [0.001, 0.008, 0.02, 0.03, 0.04, 0.6]
assert sum(bonf(ps)) == 2 and sum(bh(ps)) == 5      # BH is less conservative but still controls FDR
print("OK")
