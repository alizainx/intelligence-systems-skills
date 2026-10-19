def sim(antiwindup, steps=2000, dt=0.01):
    kp, ki, umax = 2.0, 5.0, 1.0
    x = i = 0.0
    peak_i = 0.0
    for _ in range(steps):
        e = 10.0 - x                        # unreachable setpoint saturates the actuator
        u = kp * e + ki * i
        us = max(-umax, min(umax, u))
        if not antiwindup or u == us:
            i += e * dt
        x += (us - x) * dt
        peak_i = max(peak_i, abs(i))
    return peak_i
assert sim(False) > 10 * sim(True)          # clamping stops the integrator running away
print("OK")
