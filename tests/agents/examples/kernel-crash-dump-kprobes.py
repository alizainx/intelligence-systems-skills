# Concept demo: frame-pointer unwinder over a fake stack; kprobe = pre-handler on a symbol.
mem = {0x1000: (0x2000, 0xA), 0x2000: (0x3000, 0xB), 0x3000: (0, 0xC)}   # fp -> (saved fp, return addr)
def unwind(fp, limit=16):
    out = []
    while fp and len(out) < limit: fp, ra = mem[fp]; out.append(ra)
    return out
assert unwind(0x1000) == [0xA, 0xB, 0xC]
mem[0x3000] = (0x1000, 0xC)                      # corrupt: cycle
assert len(unwind(0x1000)) == 16                 # depth limit stops a looping chain
hits = []
probes = {"do_sys_open": lambda: hits.append("open")}
def call(sym): probes.get(sym, lambda: None)()
call("do_sys_open"); call("other")
assert hits == ["open"]
print("OK")
