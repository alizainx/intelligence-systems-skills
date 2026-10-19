# Concept demo: Wayland wire header = object id (u32) | size<<16 | opcode (u32), 4-byte aligned strings.
import struct
def msg(obj, op, payload=b""):
    size = 8 + len(payload); return struct.pack("<II", obj, (size << 16) | op) + payload
def pad_str(s):
    b = s.encode() + b"\0"; return struct.pack("<I", len(b)) + b + b"\0" * (-len(b) % 4)
m = msg(1, 0, pad_str("wl_compositor"))
obj, so = struct.unpack_from("<II", m); assert obj == 1 and so >> 16 == len(m) and so & 0xFFFF == 0 and len(m) % 4 == 0
print("OK")
