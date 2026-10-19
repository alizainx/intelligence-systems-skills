# Concept demo: Metropolis sampler recovers a Gaussian posterior mean; R-hat across chains is near 1.
import math, random
data = [4.8, 5.1, 5.3, 4.9, 5.2]
logp = lambda mu: -sum((x - mu) ** 2 for x in data) / 2 - mu * mu / 200
def chain(seed):
    r = random.Random(seed); mu = r.uniform(-10, 10); out = []
    for i in range(6000):
        p = mu + r.gauss(0, 0.5)
        if math.log(r.random()) < logp(p) - logp(mu): mu = p
        if i > 1000: out.append(mu)
    return out
cs = [chain(s) for s in range(4)]
means = [sum(c) / len(c) for c in cs]; n = len(cs[0]); W = sum(sum((x - m) ** 2 for x in c) / (n - 1) for c, m in zip(cs, means)) / 4
B = n * sum((m - sum(means) / 4) ** 2 for m in means) / 3
rhat = math.sqrt(((n - 1) / n * W + B / n) / W)
assert rhat < 1.05 and abs(sum(means) / 4 - sum(data) / 5) < 0.1
print("OK")
