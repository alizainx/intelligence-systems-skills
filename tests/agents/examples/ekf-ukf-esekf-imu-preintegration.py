import random
r = random.Random(1)
x, P, Q, R, truth = 0.0, 100.0, 0.001, 1.0, 5.0
for _ in range(300):
    P += Q
    z = truth + r.gauss(0, R ** .5)
    K = P / (P + R)
    x += K * (z - x)
    P = (1 - K) * P
    assert 0 < P < 100
assert abs(x - truth) < 0.5 and P < 0.05
print("OK")
