# Concept demo: kinematic bicycle turn radius R = L / tan(delta); lateral acceleration limited by mu*g.
import math
L, mu, g = 2.7, 0.8, 9.81
R = lambda delta: L / math.tan(delta)
assert abs(R(math.radians(10)) - 15.31) < 0.01
v_max = lambda delta: math.sqrt(mu * g * R(delta))
assert abs(v_max(math.radians(10))**2 / R(math.radians(10)) - mu * g) < 1e-9
x = y = th = 0.0; v, dt, d = 5.0, 0.001, 0.1
for _ in range(int(2 * math.pi * R(d) / v / dt)):
    x += v * math.cos(th) * dt; y += v * math.sin(th) * dt; th += v / L * math.tan(d) * dt
assert math.hypot(x, y) < 0.1                       # one full revolution returns to the start
print("OK")
