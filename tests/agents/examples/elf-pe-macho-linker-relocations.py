# Concept demo: R_X86_64_PC32 = S + A - P patched into a 32-bit field; overflow detected.
import struct
def apply_pc32(image, off, S, A, base):
    P = base + off; v = S + A - P
    if not -2**31 <= v < 2**31: raise OverflowError("relocation truncated")
    struct.pack_into("<i", image, off, v)
img = bytearray(16); apply_pc32(img, 4, S=0x401100, A=-4, base=0x401000)
assert struct.unpack_from("<i", img, 4)[0] == 0x401100 - 4 - 0x401004
try: apply_pc32(img, 4, 0x7FFFFFFFFF, 0, 0x401000); raise SystemExit("no overflow check")
except OverflowError: pass
print("OK")
