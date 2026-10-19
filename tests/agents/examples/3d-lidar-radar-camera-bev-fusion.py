# Concept demo: project LiDAR points into a BEV grid and fuse per-cell evidence; radar Doppler gives radial speed.
import math
pts = [(1.2, 0.4), (1.3, 0.45), (-3.0, 2.0)]
cell = 0.5
grid = {}
for x, y in pts: grid[(math.floor(x / cell), math.floor(y / cell))] = grid.get((math.floor(x / cell), math.floor(y / cell)), 0) + 1
assert grid[(2, 0)] == 2 and len(grid) == 2
v_rel = lambda vx, vy, x, y: (vx * x + vy * y) / math.hypot(x, y)  # radial component
assert abs(v_rel(0, 5, 10, 0)) < 1e-12 and abs(v_rel(5, 0, 10, 0) - 5) < 1e-12   # tangential motion is invisible to Doppler
print("OK")
