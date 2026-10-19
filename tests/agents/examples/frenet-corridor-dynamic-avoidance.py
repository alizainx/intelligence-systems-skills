# Concept demo: Cartesian->Frenet on a straight reference; quintic lateral profile stays inside the corridor.
ref = lambda s: (s, 0.0)
to_frenet = lambda x, y: (x, y)
assert to_frenet(*ref(3.0)) == (3.0, 0.0)
quint = lambda s: 10*s**3 - 15*s**4 + 6*s**5
d0, d1 = 0.0, 2.0
profile = [d0 + (d1 - d0) * quint(i / 100) for i in range(101)]
assert max(profile) <= 2.0 + 1e-12 and min(profile) >= 0 and profile[-1] == 2.0
assert abs(profile[0]) < 1e-12
print("OK")
