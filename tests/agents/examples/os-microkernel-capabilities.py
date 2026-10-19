# Concept demo: capability derivation tree -- derive can only drop rights; revoke kills the subtree.
class Cap:
    def __init__(s, rights, parent=None): s.rights, s.parent, s.kids, s.valid = rights, parent, [], True
    def derive(s, rights):
        if rights & ~s.rights: raise PermissionError("escalation")
        c = Cap(rights, s); s.kids.append(c); return c
    def revoke(s):
        for k in s.kids: k.revoke(); k.valid = False
        s.kids = []
R, W = 1, 2
root = Cap(R | W); ro = root.derive(R); ro2 = ro.derive(R)
try: ro.derive(W); raise SystemExit("rights escalated")
except PermissionError: pass
root.revoke()
assert not ro.valid and not ro2.valid and root.valid
print("OK")
