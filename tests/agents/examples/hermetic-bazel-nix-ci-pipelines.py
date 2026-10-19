# Concept demo: content-addressed action key is stable under input order and changes with any input byte.
import hashlib
def key(cmd, inputs, env):
    h = hashlib.sha256(); h.update(cmd.encode())
    for name in sorted(inputs): h.update(name.encode()); h.update(hashlib.sha256(inputs[name]).digest())
    for k in sorted(env): h.update(f"{k}={env[k]}".encode())
    return h.hexdigest()
a = key("cc -c a.c", {"a.c": b"int x;", "a.h": b"#pragma once"}, {"SOURCE_DATE_EPOCH": "0"})
b = key("cc -c a.c", {"a.h": b"#pragma once", "a.c": b"int x;"}, {"SOURCE_DATE_EPOCH": "0"})
c = key("cc -c a.c", {"a.c": b"int y;", "a.h": b"#pragma once"}, {"SOURCE_DATE_EPOCH": "0"})
assert a == b and a != c
print("OK")
