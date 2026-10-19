# Concept demo: ViT patchify shape arithmetic and a projector that maps vision dim to LM dim.
H = W = 224; P = 16; D_v, D_l = 8, 12
n_patches = (H // P) * (W // P)
assert n_patches == 196 and (H % P, W % P) == (0, 0)
tokens = [[1.0] * D_v for _ in range(n_patches)]
Wp = [[0.1] * D_l for _ in range(D_v)]
proj = [[sum(t[i] * Wp[i][j] for i in range(D_v)) for j in range(D_l)] for t in tokens]
assert len(proj) == n_patches and len(proj[0]) == D_l
print("OK")
