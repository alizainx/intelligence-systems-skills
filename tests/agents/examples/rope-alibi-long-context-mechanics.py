# Concept demo: RoPE inner products depend only on relative position (p - k).
import math
def rot(x, pos, theta=10000.0):
    out = []
    for i in range(0, len(x), 2):
        a = pos * theta ** (-i / len(x)); c, s = math.cos(a), math.sin(a)
        out += [x[i] * c - x[i + 1] * s, x[i] * s + x[i + 1] * c]
    return out
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
q, k = [0.3, -1.0, 0.7, 0.2], [1.1, 0.4, -0.5, 0.9]
assert abs(dot(rot(q, 10), rot(k, 7)) - dot(rot(q, 103), rot(k, 100))) < 1e-9
assert abs(dot(rot(q, 10), rot(k, 7)) - dot(rot(q, 11), rot(k, 7))) > 1e-6
print("OK")
