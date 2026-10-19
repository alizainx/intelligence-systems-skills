# Concept demo: dimensional analysis -- find exponents so that L^a g^b has units of time (Buckingham pi).
from fractions import Fraction
# dims as (M, L, T): L=(0,1,0), g=(0,1,-2); want T^1 = L^a g^b
a, b = Fraction(1, 2), Fraction(-1, 2)
dims = tuple(a * x + b * y for x, y in zip((0, 1, 0), (0, 1, -2)))
assert dims == (0, 0, 1)                           # period ~ sqrt(L/g), no experiment needed
print("OK")
