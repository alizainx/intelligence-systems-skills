import hashlib, io, tarfile
def build():
    b = io.BytesIO()
    with tarfile.open(fileobj=b, mode="w") as t:
        for name, data in sorted({"b.txt": b"2", "a.txt": b"1"}.items()):
            ti = tarfile.TarInfo(name); ti.size = len(data); ti.mtime = 0; ti.uid = ti.gid = 0; ti.uname = ti.gname = ""
            t.addfile(ti, io.BytesIO(data))
    return hashlib.sha256(b.getvalue()).hexdigest()
assert build() == build()                      # normalized mtime/owner/order -> bit-identical artifact
print("OK")
