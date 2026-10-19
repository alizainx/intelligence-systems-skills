# Concept demo: TTC and RSS minimum safe longitudinal distance.
def ttc(gap, v_rel): return float("inf") if v_rel <= 0 else gap / v_rel
def rss_d(vr, vf, rho=0.5, a_max=3.0, b_min=4.0, b_max=8.0):
    return vr * rho + 0.5 * a_max * rho ** 2 + (vr + rho * a_max) ** 2 / (2 * b_min) - vf ** 2 / (2 * b_max)
assert ttc(20, 10) == 2.0 and ttc(20, -1) == float("inf")
assert rss_d(20, 20) > rss_d(10, 10) > 0
assert rss_d(20, 20) < 100
print("OK")
