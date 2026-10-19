# Concept demo: CCM buck Vout = D*Vin from volt-second balance; Clarke/Park transform turns balanced AC into DC.
import math
D, Vin = 0.4, 12.0
Vout = (Vin * D * 1.0 + 0.0 * (1 - D))
assert abs(Vout - 4.8) < 1e-12
def park(ia, ib, ic, th):
    al = (2 * ia - ib - ic) / 3; be = (ib - ic) / math.sqrt(3)
    return al * math.cos(th) + be * math.sin(th), -al * math.sin(th) + be * math.cos(th)
for k in range(50):
    th = 2 * math.pi * k / 50; I = 3.0
    ia, ib, ic = I * math.cos(th), I * math.cos(th - 2 * math.pi / 3), I * math.cos(th + 2 * math.pi / 3)
    d, q = park(ia, ib, ic, th)
    assert abs(d - I) < 1e-9 and abs(q) < 1e-9
print("OK")
