# Concept demo: Nim `distinct` types -- same representation, no accidental mixing.
class Meters(float):
    def __add__(s, o):
        if not isinstance(o, Meters): raise TypeError("distinct types")
        return Meters(float(s) + float(o))
assert Meters(1) + Meters(2) == 3
try: Meters(1) + 2.0; raise SystemExit("mixed distinct types")
except TypeError: pass
print("OK")
