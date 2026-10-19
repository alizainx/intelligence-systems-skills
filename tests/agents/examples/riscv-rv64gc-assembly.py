# Concept demo: RISC-V I-type encode/decode round trip.
def addi(rd, rs1, imm): return ((imm & 0xFFF) << 20) | (rs1 << 15) | (0 << 12) | (rd << 7) | 0x13
def decode(w):
    imm = w >> 20; imm -= 4096 if imm & 0x800 else 0
    return {"op": w & 0x7F, "rd": (w >> 7) & 31, "rs1": (w >> 15) & 31, "imm": imm}
assert addi(1, 0, 1) == 0x00100093              # addi x1, x0, 1
d = decode(addi(5, 6, -7))
assert d == {"op": 0x13, "rd": 5, "rs1": 6, "imm": -7}
print("OK")
