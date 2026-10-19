# Concept demo: Reynolds number regime and the 1-D heat equation (explicit FTCS) is stable only for r = a*dt/dx^2 <= 0.5.
Re = lambda rho, v, D, mu: rho * v * D / mu
assert Re(1000, 0.1, 0.02, 1e-3) == 2000 and Re(1000, 1.0, 0.02, 1e-3) > 4000
def ftcs(r, steps=400, n=21):
    u = [0.0] * n; u[n // 2] = 1.0
    for _ in range(steps): u = [0.0] + [u[i] + r * (u[i - 1] - 2 * u[i] + u[i + 1]) for i in range(1, n - 1)] + [0.0]
    return max(abs(x) for x in u)
assert ftcs(0.4) < 1.0 and ftcs(0.6) > 1e3
print("OK")
