# Concept demo: MVCC visibility [xmin, xmax) under a snapshot; write skew is possible under SI (the SSI motivation).
class DB:
    def __init__(s): s.v = []; s.xid = 0
    def begin(s): s.xid += 1; return s.xid
    def write(s, k, val, xid):
        for r in s.v:
            if r["k"] == k and r["xmax"] is None: r["xmax"] = xid
        s.v.append(dict(k=k, val=val, xmin=xid, xmax=None))
    def read(s, k, snap): return [r["val"] for r in s.v if r["k"] == k and r["xmin"] <= snap and (r["xmax"] is None or r["xmax"] > snap)]
db = DB(); t0 = db.begin(); db.write("x", 1, t0)
snap = db.begin(); t2 = db.begin(); db.write("x", 2, t2)
assert db.read("x", snap) == [1] and db.read("x", t2) == [2]       # reader keeps its snapshot
db2 = DB(); a = db2.begin(); db2.write("d1", 1, a); db2.write("d2", 1, a)
s1, s2 = db2.begin(), db2.begin()
c1 = db2.read("d1", s1)[0] + db2.read("d2", s1)[0]; c2 = db2.read("d1", s2)[0] + db2.read("d2", s2)[0]
if c1 >= 2: db2.write("d1", 0, s1)
if c2 >= 2: db2.write("d2", 0, s2)
assert db2.read("d1", db2.begin())[0] + db2.read("d2", db2.begin())[0] == 0   # both saw 2, both left: invariant (>=1) broken
print("OK")
