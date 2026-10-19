# Concept demo: write-ahead journal -- only transactions with a commit record are replayed.
def replay(disk, journal):
    pending, out = {}, dict(disk)
    for rec in journal:
        if rec[0] == "write": pending[rec[1]] = rec[2]
        elif rec[0] == "commit": out.update(pending); pending = {}
    return out
disk = {"a": 1}
assert replay(disk, [("write", "a", 2), ("commit",)]) == {"a": 2}
assert replay(disk, [("write", "a", 2)]) == {"a": 1}             # crash before commit -> old state
print("OK")
