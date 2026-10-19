# Concept demo: von Mises of uniaxial stress equals that stress; hydrostatic stress gives zero equivalent stress.
import math
def vm(s):
    xx, yy, zz, xy, yz, zx = s
    return math.sqrt(0.5 * ((xx - yy) ** 2 + (yy - zz) ** 2 + (zz - xx) ** 2) + 3 * (xy ** 2 + yz ** 2 + zx ** 2))
assert abs(vm((250, 0, 0, 0, 0, 0)) - 250) < 1e-9
assert vm((100, 100, 100, 0, 0, 0)) < 1e-9
assert abs(vm((0, 0, 0, 100, 0, 0)) - 100 * math.sqrt(3)) < 1e-9    # pure shear
print("OK")
