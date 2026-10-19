# Concept demo: dm-verity style Merkle tree -- flipping any block changes the root hash.
import hashlib
H = lambda b: hashlib.sha256(b).digest()
def root(blocks):
    lvl = [H(b) for b in blocks]
    while len(lvl) > 1:
        if len(lvl) % 2: lvl.append(lvl[-1])
        lvl = [H(lvl[i] + lvl[i + 1]) for i in range(0, len(lvl), 2)]
    return lvl[0]
blocks = [bytes([i]) * 4096 for i in range(8)]
good = root(blocks)
for i in range(8):
    t = blocks[:]; t[i] = b"x" + t[i][1:]
    assert root(t) != good
print("OK")
