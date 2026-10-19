# Concept demo: computed torque cancels nonlinear dynamics so error obeys e'' + Kd e' + Kp e = 0 and converges.
import math
m, l, g = 1.0, 1.0, 9.81; Kp, Kd = 100.0, 20.0; dt = 0.001
q, dq = 1.0, 0.0
for k in range(5000):
    qd, dqd, ddqd = 0.0, 0.0, 0.0
    v = ddqd + Kd * (dqd - dq) + Kp * (qd - q)
    tau = m * l * l * v + m * g * l * math.sin(q)      # M(q) v + g(q)
    ddq = (tau - m * g * l * math.sin(q)) / (m * l * l)
    dq += ddq * dt; q += dq * dt
assert abs(q) < 1e-3
sat = lambda s, phi=0.1: max(-1, min(1, s / phi))      # boundary-layer sign() avoids chattering
assert sat(0.05) == 0.5 and sat(5) == 1
print("OK")
