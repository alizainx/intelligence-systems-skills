# Concept demo: DDS QoS request/offer compatibility (reliability and durability are ordered).
REL = {"best_effort": 0, "reliable": 1}; DUR = {"volatile": 0, "transient_local": 1}
def compatible(pub, sub): return REL[pub["rel"]] >= REL[sub["rel"]] and DUR[pub["dur"]] >= DUR[sub["dur"]]
assert compatible({"rel": "reliable", "dur": "transient_local"}, {"rel": "best_effort", "dur": "volatile"})
assert not compatible({"rel": "best_effort", "dur": "volatile"}, {"rel": "reliable", "dur": "volatile"})
assert not compatible({"rel": "reliable", "dur": "volatile"}, {"rel": "reliable", "dur": "transient_local"})
print("OK")
