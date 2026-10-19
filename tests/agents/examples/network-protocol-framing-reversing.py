# Concept demo: infer the length-field offset from captured frames (value == bytes remaining).
import struct
frames = [struct.pack(">BHB", 7, n, 9) + b"x" * n for n in (3, 10, 1, 25)]
def infer(frames):
    for off in range(0, 4):
        if all(len(f) >= off + 2 and struct.unpack_from(">H", f, off)[0] == len(f) - off - 3 for f in frames): return off
assert infer(frames) == 1
print("OK")
