# Concept demo: dispatch on all argument types; type-stable results.
from functools import singledispatch
@singledispatch
def area(s): raise TypeError("no method")
@area.register
def _(s: int): return s * s
@area.register
def _(s: float): return s * s
assert area(3) == 9 and type(area(3)) is int and type(area(1.5)) is float
try: area("x"); raise SystemExit("dispatched on unsupported type")
except TypeError: pass
print("OK")
