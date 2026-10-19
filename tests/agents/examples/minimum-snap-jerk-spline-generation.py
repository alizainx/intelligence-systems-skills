# quintic with p(0)=0,v(0)=0,a(0)=0,p(T)=1,v(T)=0,a(T)=0 : closed form 10s^3-15s^4+6s^5
T = 2.0
p = lambda t: (lambda s: 10*s**3 - 15*s**4 + 6*s**5)(t / T)
d = lambda f, t, h=1e-5: (f(t + h) - f(t - h)) / (2 * h)
v = lambda t: d(p, t); a = lambda t: d(v, t, 1e-4)
assert abs(p(0)) < 1e-12 and abs(p(T) - 1) < 1e-12
assert abs(v(1e-3)) < 1e-4 and abs(v(T - 1e-3)) < 1e-4
assert abs(a(2e-3)) < 2e-2 and abs(a(T - 2e-3)) < 2e-2
assert all(p(i * T / 100) <= p((i + 1) * T / 100) for i in range(100))   # monotone, no overshoot
print("OK")
