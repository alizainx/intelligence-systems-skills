# Concept demo: scalar DARE by iteration gives a stabilising gain and beats an arbitrary stabilising gain on cost.
a, b, q, r = 1.2, 1.0, 1.0, 0.1                    # open loop unstable
P = q
for _ in range(1000): P = q + a * a * P - (a * b * P) ** 2 / (r + b * b * P)
K = a * b * P / (r + b * b * P)
assert abs(a - b * K) < 1
def cost(K, x0=1.0, n=500):
    x, c = x0, 0.0
    for _ in range(n): u = -K * x; c += q * x * x + r * u * u; x = a * x + b * u
    return c
assert cost(K) <= cost(0.9) + 1e-9 and abs(cost(K) - P) < 1e-6
print("OK")
