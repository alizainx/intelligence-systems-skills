# Concept demo: signature scan of a flash image at arbitrary offsets.
SIG = {b"hsqs": "squashfs", b"\x27\x05\x19\x56": "uImage", b"\x1f\x8b\x08": "gzip"}
blob = bytearray(b"\xff" * 4096)
blob[0x100:0x104] = b"hsqs"; blob[0x400:0x404] = b"\x27\x05\x19\x56"; blob[0x800:0x803] = b"\x1f\x8b\x08"
found = sorted((i, n) for s, n in SIG.items() for i in range(len(blob)) if blob.startswith(s, i))
assert found == [(0x100, "squashfs"), (0x400, "uImage"), (0x800, "gzip")]
print("OK")
