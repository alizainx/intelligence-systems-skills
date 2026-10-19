# Concept demo: a Huffman code's average length L satisfies H <= L < H + 1.
import heapq, math
from collections import Counter
text = "abracadabra alakazam" * 20
cnt = Counter(text); n = len(text); H = -sum(c / n * math.log2(c / n) for c in cnt.values())
h = [(c, i, {s: ""}) for i, (s, c) in enumerate(cnt.items())]; heapq.heapify(h); k = len(h)
while len(h) > 1:
    a, b = heapq.heappop(h), heapq.heappop(h)
    heapq.heappush(h, (a[0] + b[0], k, {**{s: "0" + c for s, c in a[2].items()}, **{s: "1" + c for s, c in b[2].items()}})); k += 1
code = h[0][2]; L = sum(cnt[s] * len(code[s]) for s in cnt) / n
assert H <= L < H + 1
print("OK")
