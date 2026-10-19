# Concept demo: weighted attribute fingerprint recovers a moved/renamed element; below threshold it refuses.
fp = {"id": "buy-btn", "text": "Buy now", "role": "button", "cls": "primary"}
W = {"id": .4, "text": .3, "role": .2, "cls": .1}
score = lambda e: sum(W[k] for k in W if e.get(k) == fp[k])
page = [{"id": "x1", "text": "Buy now", "role": "button", "cls": "primary"}, {"id": "x2", "text": "Cancel", "role": "button", "cls": "secondary"}]
best = max(page, key=score)
assert best["id"] == "x1" and score(best) >= 0.5                  # id changed but 3/4 attributes still match
assert score({"id": "z", "text": "Help", "role": "link", "cls": "c"}) < 0.5
print("OK")
