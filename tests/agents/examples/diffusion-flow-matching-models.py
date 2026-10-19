# Concept demo: the DDPM forward process reaches N(0,1) and the closed-form q(x_t|x_0) matches iterated noising.
import math, random
sched = lambda T: [1e-4 + (0.02 - 1e-4) * t / (T - 1) for t in range(T)]
full = 1.0
for b in sched(1000): full *= 1 - b
assert full < 1e-3                                 # standard 1000-step schedule destroys the signal
T = 100; betas = [b * 10 for b in sched(T)]        # shorter schedule so the Monte Carlo below is cheap
abar = 1.0
for b in betas: abar *= 1 - b
r = random.Random(0); x0 = 3.0; N = 5000; xs = []
for _ in range(N):
    x = x0
    for b in betas: x = math.sqrt(1 - b) * x + math.sqrt(b) * r.gauss(0, 1)
    xs.append(x)
m = sum(xs) / N; v = sum((x - m) ** 2 for x in xs) / N
assert abs(m - math.sqrt(abar) * x0) < 0.05 and abs(v - (1 - abar)) < 0.05
print("OK")
