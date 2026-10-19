# Concept demo: idempotent submit -- a retried POST with the same key must not create a second order; irreversible step needs confirmation.
orders, seen = [], {}
def submit(key, payload, confirmed):
    if not confirmed: raise PermissionError("needs user confirmation")
    if key in seen: return seen[key]
    orders.append(payload); seen[key] = len(orders); return seen[key]
assert submit("k1", "item", True) == 1 and submit("k1", "item", True) == 1 and len(orders) == 1
try: submit("k2", "item", False); raise SystemExit("irreversible action without confirmation")
except PermissionError: pass
print("OK")
