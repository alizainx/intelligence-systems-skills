# Concept demo: trapezoidal collocation defects vanish for the exact solution of x'=u, u=const.
N, T = 10, 1.0; h = T / N; u = 2.0
x = [u * h * k for k in range(N + 1)]
defects = [x[k + 1] - x[k] - h / 2 * (u + u) for k in range(N)]
assert max(abs(d) for d in defects) < 1e-12
x_bad = x[:]; x_bad[5] += 0.1
assert max(abs(x_bad[k + 1] - x_bad[k] - h * u) for k in range(N)) > 0.09
print("OK")
