import struct, sys
data = open(sys.executable, "rb").read(64) if open(sys.executable, "rb").read(4) == b"\x7fELF" else None
if data is None:
    import shutil; data = open(shutil.which("ls"), "rb").read(64)
assert data[:4] == b"\x7fELF"
cls, endian = data[4], data[5]
assert cls in (1, 2) and endian in (1, 2)
e_type, e_machine = struct.unpack_from("<HH" if endian == 1 else ">HH", data, 16)
assert e_type in (2, 3) and e_machine in (0x3E, 0xB7, 0xF3, 3, 40)   # EXEC/DYN on x86-64/AArch64/RISC-V/x86/ARM
print("OK")
