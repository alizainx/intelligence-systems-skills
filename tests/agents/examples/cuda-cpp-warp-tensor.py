# Concept demo: warp shuffle-down reduction and shared-memory bank-conflict padding.
lanes = list(range(32))
v = lanes[:]
off = 16
while off:
    v = [v[i] + (v[i + off] if i + off < 32 else 0) for i in range(32)]
    off //= 2
assert v[0] == sum(lanes)                       # lane 0 holds the warp sum after 5 steps
banks = lambda stride: len({(i * stride) % 32 for i in range(32)})
assert banks(32) == 1 and banks(33) == 32       # column access: 32-way conflict vs padded conflict-free
print("OK")
