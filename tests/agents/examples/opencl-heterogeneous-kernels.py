# Concept demo: tiled work-group reduction with a global bounds guard matches the serial sum.
N, WG = 1000, 64
data = list(range(N))
partials = []
for g in range(0, N, WG):
    tile = [data[i] if i < N else 0 for i in range(g, g + WG)]    # if (gid < N) guard
    s = WG
    while s > 1:
        s //= 2
        tile = [tile[i] + tile[i + s] if i < s else tile[i] for i in range(WG)]  # barrier between steps
    partials.append(tile[0])
assert sum(partials) == sum(data)
print("OK")
