# Concept demo: AArch64 fixed 32-bit encodings and the 16-byte SP alignment rule.
def movz(rd, imm16, sf=1): return (sf << 31) | (0b10100101 << 23) | (imm16 << 5) | rd
def add_imm(rd, rn, imm12, sf=1): return (sf << 31) | (0b00100010 << 23) | (imm12 << 10) | (rn << 5) | rd
assert movz(0, 1) == 0xD2800020                 # mov x0, #1
assert add_imm(0, 0, 1) == 0x91000400           # add x0, x0, #1
frame = lambda locals_: (locals_ + 16 + 15) & ~15   # fp/lr pair + locals, rounded to 16
assert all(frame(n) % 16 == 0 for n in range(0, 200))
print("OK")
