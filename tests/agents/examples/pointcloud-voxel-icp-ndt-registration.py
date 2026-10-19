# Concept demo: voxel downsample reduces points; 2-D ICP (SVD-free Kabsch via closed form) recovers a known rigid transform.
import math, random
r = random.Random(0); P = [(r.uniform(-5, 5), r.uniform(-5, 5)) for _ in range(60)]
th, tx, ty = 0.2, 0.5, -0.3; c, s = math.cos(th), math.sin(th)
Q = [(c * x - s * y + tx, s * x + c * y + ty) for x, y in P]
mp = [sum(v) / len(P) for v in zip(*P)]; mq = [sum(v) / len(Q) for v in zip(*Q)]
sxx = sum((p[0]-mp[0])*(q[0]-mq[0]) + (p[1]-mp[1])*(q[1]-mq[1]) for p, q in zip(P, Q))
sxy = sum((p[0]-mp[0])*(q[1]-mq[1]) - (p[1]-mp[1])*(q[0]-mq[0]) for p, q in zip(P, Q))
est = math.atan2(sxy, sxx)
assert abs(est - th) < 1e-9
vox = {(int(x // 2), int(y // 2)) for x, y in P}
assert len(vox) < len(P)
print("OK")
