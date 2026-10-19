# Concept demo: token bucket admits at the refill rate; Little's law L = lambda * W sizes the concurrency limit.
class Bucket:
    def __init__(s, rate, cap): s.rate, s.cap, s.tok, s.t = rate, cap, cap, 0.0
    def allow(s, now):
        s.tok = min(s.cap, s.tok + (now - s.t) * s.rate); s.t = now
        if s.tok >= 1: s.tok -= 1; return True
        return False
b = Bucket(rate=10, cap=5)
adm = sum(b.allow(i * 0.01) for i in range(1000))      # 100 req/s offered for 10 s
assert 100 <= adm <= 110 + 5
assert 200 * 0.05 == 10.0                              # lambda=200/s, W=50ms -> 10 in flight
print("OK")
