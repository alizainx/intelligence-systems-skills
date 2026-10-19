import hashlib, hmac, os
key = os.urandom(32); msg = b"pay 10"
tag = hmac.new(key, msg, hashlib.sha256).digest()
assert hmac.compare_digest(tag, hmac.new(key, msg, hashlib.sha256).digest())
assert not hmac.compare_digest(tag, hmac.new(key, b"pay 99", hashlib.sha256).digest())
assert hashlib.sha256(b"abc").hexdigest() == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
n1, n2 = os.urandom(12), os.urandom(12)
assert n1 != n2                                   # fresh nonce per message
print("OK")
