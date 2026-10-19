import struct
def parse(buf):
    out, o = [], 0
    while o < len(buf):
        if len(buf) - o < 4: raise ValueError("truncated header")
        (n,) = struct.unpack_from(">I", buf, o); o += 4
        if n > len(buf) - o: raise ValueError("length exceeds remaining")   # check before slicing
        out.append(buf[o:o + n]); o += n
    return out
assert parse(struct.pack(">I", 3) + b"abc" + struct.pack(">I", 0)) == [b"abc", b""]
for bad in (b"\x00\x00", struct.pack(">I", 2**32 - 1) + b"x"):
    try: parse(bad); raise SystemExit("accepted malformed input")
    except ValueError: pass
print("OK")
