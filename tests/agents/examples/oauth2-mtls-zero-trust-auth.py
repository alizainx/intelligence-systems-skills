# Concept demo: PKCE -- the verifier must hash to the challenge; a stolen auth code alone is useless.
import base64, hashlib, os
b64 = lambda b: base64.urlsafe_b64encode(b).rstrip(b"=").decode()
verifier = b64(os.urandom(32)); challenge = b64(hashlib.sha256(verifier.encode()).digest())
redeem = lambda v: b64(hashlib.sha256(v.encode()).digest()) == challenge
assert redeem(verifier) and not redeem(b64(os.urandom(32)))
# RFC 7636 test vector
assert b64(hashlib.sha256(b"dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk").digest()) == "E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM"
print("OK")
