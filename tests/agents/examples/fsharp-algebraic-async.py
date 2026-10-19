# Concept demo: units of measure -- adding mismatched units is a type error; DU exhaustiveness.
class Qty:
    def __init__(s, v, u): s.v, s.u = v, u
    def __add__(s, o):
        if s.u != o.u: raise TypeError(f"{s.u} + {o.u}")
        return Qty(s.v + o.v, s.u)
assert (Qty(1, "m") + Qty(2, "m")).v == 3
try: Qty(1, "m") + Qty(1, "s"); raise SystemExit("unit mismatch accepted")
except TypeError: pass
print("OK")
