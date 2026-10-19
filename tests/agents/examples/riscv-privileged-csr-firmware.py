# Concept demo: mcause decode (MSB = interrupt) and mstatus.MPP field read/modify/write.
XLEN = 64
def decode(mcause): return ("irq" if mcause >> (XLEN - 1) else "exc", mcause & ((1 << (XLEN - 1)) - 1))
assert decode(0x8000000000000007) == ("irq", 7)          # machine timer interrupt
assert decode(2) == ("exc", 2)                           # illegal instruction
MPP = 0b11 << 11
set_mpp = lambda ms, mode: (ms & ~MPP) | (mode << 11)
ms = set_mpp(0xFFFFFFFF, 0b00)
assert (ms >> 11) & 3 == 0 and ms & 1 == 1               # only MPP changed
print("OK")
