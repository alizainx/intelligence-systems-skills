# Concept demo: BT tick semantics -- Sequence stops at first FAILURE, Fallback at first SUCCESS, RUNNING propagates.
S, F, R = "SUCCESS", "FAILURE", "RUNNING"
def seq(*ch):
    def t():
        for c in ch:
            r = c()
            if r != S: return r
        return S
    return t
def fb(*ch):
    def t():
        for c in ch:
            r = c()
            if r != F: return r
        return F
    return t
log = []
act = lambda name, r: lambda: (log.append(name), r)[1]
tree = fb(seq(act("battery_ok", F), act("go", S)), seq(act("dock", R), act("never", S)))
assert tree() == R and log == ["battery_ok", "dock"]
print("OK")
