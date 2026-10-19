# Concept demo: IMU preintegration is independent of the starting state; bad time offset biases the estimate.
dt = 0.01; acc = [1.0] * 100
dv = sum(a * dt for a in acc); dp = sum(sum(acc[:i + 1]) * dt * dt for i in range(100))
assert abs(dv - 1.0) < 1e-12 and abs(dp - 0.5) < 0.02
off = lambda t_off, rate=2.0: rate * t_off        # position error from camera/IMU time offset at 2 m/s
assert off(0.0) == 0 and off(0.02) == 0.04
print("OK")
