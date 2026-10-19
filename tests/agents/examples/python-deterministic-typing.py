from dataclasses import dataclass, FrozenInstanceError
@dataclass(frozen=True, slots=True)
class Point:
    x: int
    y: int
p = Point(1, 2)
try:
    p.x = 3
    raise SystemExit("mutated frozen dataclass")
except FrozenInstanceError:
    pass
def f(xs=None):
    xs = [] if xs is None else xs
    xs.append(1)
    return xs
assert f() == [1] and f() == [1]  # no shared mutable default
print("OK")
