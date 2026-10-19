# Concept demo: invariant colouring shows a mutilated chessboard cannot be domino-tiled; pigeonhole on residues.
cells = [(r, c) for r in range(8) for c in range(8) if (r, c) not in ((0, 0), (7, 7))]
black = sum((r + c) % 2 == 0 for r, c in cells); white = len(cells) - black
assert black != white                              # every domino covers one of each colour -> impossible
import random
xs = random.Random(0).sample(range(1000), 11)
assert len({x % 10 for x in xs}) <= 10 and any(a != b and (a - b) % 10 == 0 for a in xs for b in xs)
print("OK")
