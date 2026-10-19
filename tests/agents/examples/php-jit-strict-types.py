# Concept demo: strict_types -- no silent coercion; backed enums reject unknown values.
from enum import Enum
def strict_int(v):
    if type(v) is not int: raise TypeError("strict_types")
    return v
assert strict_int(5) == 5
for bad in ("5", 5.0, True):
    try: strict_int(bad); raise SystemExit("coerced")
    except TypeError: pass
class Status(str, Enum): ACTIVE = "active"; OFF = "off"
assert Status("active") is Status.ACTIVE
try: Status("nope"); raise SystemExit("unknown enum case")
except ValueError: pass
print("OK")
