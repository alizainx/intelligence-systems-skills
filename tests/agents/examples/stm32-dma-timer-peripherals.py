# Concept demo: circular DMA with half/full-transfer callbacks processes every sample exactly once.
BUF = 8; ring = [None] * BUF; out = []
def dma(n):
    for i in range(n):
        ring[i % BUF] = i
        if (i + 1) % BUF == BUF // 2: out.extend(ring[: BUF // 2])      # HT callback
        if (i + 1) % BUF == 0: out.extend(ring[BUF // 2:])              # TC callback
dma(64)
assert out == list(range(64))
print("OK")
