# Concept demo: project then unproject recovers the ray; undistortion inverts Brown-Conrady radial distortion.
fx = fy = 500.0; cx, cy = 320.0, 240.0
proj = lambda X: (fx * X[0] / X[2] + cx, fy * X[1] / X[2] + cy)
unproj = lambda u, d: ((u[0] - cx) / fx * d, (u[1] - cy) / fy * d, d)
X = (0.4, -0.2, 2.0); u = proj(X)
assert all(abs(a - b) < 1e-12 for a, b in zip(unproj(u, X[2]), X))
k1 = -0.2
distort = lambda r: r * (1 + k1 * r * r)
def undistort(rd):
    r = rd
    for _ in range(50): r = rd / (1 + k1 * r * r)
    return r
assert abs(undistort(distort(0.5)) - 0.5) < 1e-9
print("OK")
