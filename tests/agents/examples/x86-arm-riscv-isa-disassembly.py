# Concept demo: linear-sweep disassembly of a tiny x86-64 subset; sweeping from a wrong offset desyncs.
import struct
def sweep(code, i=0):
    out = []
    while i < len(code):
        b = code[i]
        if b == 0x90: out.append("nop"); i += 1
        elif b == 0xC3: out.append("ret"); i += 1
        elif 0xB8 <= b <= 0xBF: out.append(f"mov r{b - 0xB8}, {struct.unpack_from('<I', code, i + 1)[0]}"); i += 5
        else: out.append("db"); i += 1
    return out
code = bytes([0xB8, 0x2A, 0, 0, 0, 0x90, 0xC3])
assert sweep(code) == ["mov r0, 42", "nop", "ret"]
assert sweep(code, 1)[0] == "db"                  # misaligned start decodes garbage
print("OK")
