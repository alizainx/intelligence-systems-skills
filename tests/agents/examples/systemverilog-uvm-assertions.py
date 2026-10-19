# Concept demo: SVA "valid && !ready |=> $stable(data) && valid" checked over cycle traces.
def check(trace):
    for prev, cur in zip(trace, trace[1:]):
        if prev["valid"] and not prev["ready"]:
            if not (cur["valid"] and cur["data"] == prev["data"]): return False
    return True
good = [dict(valid=1, ready=0, data=5), dict(valid=1, ready=0, data=5), dict(valid=1, ready=1, data=5)]
bad = [dict(valid=1, ready=0, data=5), dict(valid=1, ready=1, data=6)]
assert check(good) and not check(bad)
print("OK")
