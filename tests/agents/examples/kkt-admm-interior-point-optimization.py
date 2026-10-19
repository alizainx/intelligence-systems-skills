# Concept demo: equality-constrained QP min x1^2+x2^2 s.t. x1+x2=1 -- KKT stationarity/feasibility hold at (0.5, 0.5).
x = (0.5, 0.5); lam = -1.0
grad = (2 * x[0] + lam, 2 * x[1] + lam)
assert max(abs(g) for g in grad) < 1e-12 and abs(x[0] + x[1] - 1) < 1e-12
# ADMM for lasso 1-D: min 0.5(x-3)^2 + |x| has soft-threshold solution 2
rho, z, u = 1.0, 0.0, 0.0
for _ in range(200):
    xk = (3 + rho * (z - u)) / (1 + rho)
    v = xk + u; z = max(0, abs(v) - 1 / rho) * (1 if v >= 0 else -1); u += xk - z
assert abs(z - 2.0) < 1e-6
print("OK")
