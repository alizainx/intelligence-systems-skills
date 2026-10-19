# Concept demo: persistent structures share tails; ref updates retry on conflict (CAS loop).
import threading
base = (1, (2, (3, None)))
a = (0, base); b = (9, base)
assert a[1] is base and b[1] is base            # structural sharing, no copying
class Ref:
    def __init__(s): s.v, s.l = 0, threading.Lock()
    def alter(s, f):
        while True:
            seen = s.v; new = f(seen)
            with s.l:
                if s.v == seen: s.v = new; return
r = Ref(); ts = [threading.Thread(target=lambda: [r.alter(lambda x: x + 1) for _ in range(500)]) for _ in range(4)]
[t.start() for t in ts]; [t.join() for t in ts]
assert r.v == 2000
print("OK")
