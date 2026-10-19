# Concept demo: window watchdog trips on a too-early or too-late kick; ASIL-D single-point-fault metric >= 99%.
def wdg(kicks, lo=8, hi=12):
    last = 0
    for t in kicks:
        if not lo <= t - last <= hi: return "RESET"
        last = t
    return "OK"
assert wdg([10, 20, 30]) == "OK" and wdg([10, 15]) == "RESET" and wdg([10, 30]) == "RESET"
spfm = lambda lam_total, lam_spf_residual: 1 - lam_spf_residual / lam_total
assert spfm(100.0, 0.5) >= 0.99 and spfm(100.0, 5.0) < 0.99
print("OK")
