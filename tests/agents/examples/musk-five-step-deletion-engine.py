# Concept demo: delete parts with no owned requirement; if < 10% had to be restored, you did not delete enough.
parts = {"p1": "REQ-1 (alice)", "p2": None, "p3": "REQ-2 (bob)", "p4": None, "p5": "legacy (nobody)"}
owned = lambda r: r is not None and "nobody" not in r
kept = {k for k, r in parts.items() if owned(r)}; deleted = set(parts) - kept
assert kept == {"p1", "p3"} and deleted == {"p2", "p4", "p5"}
restored = {"p4"}
assert 0.10 <= len(restored) / len(deleted) <= 0.5   # healthy: some restoration proves deletion was aggressive
print("OK")
