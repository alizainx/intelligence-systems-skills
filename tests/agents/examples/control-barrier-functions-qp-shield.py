# Concept demo: CBF safety filter -- minimally modify u so h' + alpha*h >= 0; the closed loop never leaves the safe set.
x, dt, alpha, xmax = 0.0, 0.01, 2.0, 1.0           # x' = u, safe set h = xmax - x >= 0
for _ in range(2000):
    u_nom = 3.0                                    # nominal controller pushes toward the wall
    u = min(u_nom, alpha * (xmax - x))             # closed-form 1-D CBF-QP: -u + alpha*h >= 0
    x += u * dt
    assert x <= xmax + 1e-9
assert xmax - x < 1e-3
print("OK")
