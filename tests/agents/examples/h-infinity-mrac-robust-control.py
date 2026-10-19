# Concept demo: MIT-rule MRAC adapts an unknown plant gain so the output tracks the reference model.
dt, gamma = 0.001, 5.0
ym = y = th = 0.0; km, k_true = 1.0, 3.0
for k in range(60000):
    r = 1.0 if (k // 10000) % 2 == 0 else -1.0
    ym += dt * (-ym + km * r)
    u = th * r
    y += dt * (-y + k_true * u)
    e = y - ym
    th += dt * (-gamma * e * ym)
assert abs(th - km / k_true) < 0.02
print("OK")
