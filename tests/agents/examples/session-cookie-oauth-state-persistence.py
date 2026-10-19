# Concept demo: storage-state round trip keeps cookies; expired cookies are dropped; OAuth state must match.
import json, time, secrets
state = {"cookies": [{"name": "sid", "value": "a", "expires": time.time() + 3600}, {"name": "old", "value": "b", "expires": time.time() - 1}]}
blob = json.dumps(state); back = json.loads(blob)
live = [c for c in back["cookies"] if c["expires"] > time.time()]
assert [c["name"] for c in live] == ["sid"]
sent = secrets.token_urlsafe(16)
check = lambda recv: secrets.compare_digest(sent, recv)
assert check(sent) and not check("forged")
print("OK")
