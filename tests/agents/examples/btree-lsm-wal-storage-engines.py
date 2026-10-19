import json, os, tempfile
class KV:
    def __init__(s, path): s.p, s.d = path, {}; s.replay()
    def replay(s):
        if os.path.exists(s.p):
            for line in open(s.p):
                try: r = json.loads(line)
                except ValueError: break          # torn tail record: stop at last good one
                s.d[r["k"]] = r["v"]
    def put(s, k, v):
        with open(s.p, "a") as f:
            f.write(json.dumps({"k": k, "v": v}) + "\n"); f.flush(); os.fsync(f.fileno())
        s.d[k] = v
p = os.path.join(tempfile.mkdtemp(), "wal")
a = KV(p); a.put("x", 1); a.put("y", 2)
open(p, "a").write('{"k": "z", "v"')           # crash mid-write
b = KV(p); c = KV(p)
assert b.d == c.d == {"x": 1, "y": 2}           # replay is idempotent and ignores the torn record
print("OK")
