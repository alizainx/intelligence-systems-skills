# Concept demo: LoRA with B=0 starts as the identity delta; trainable params = r(d_in+d_out) << d_in*d_out.
d_in, d_out, r_ = 512, 512, 8
A = [[0.01] * d_in for _ in range(r_)]; B = [[0.0] * r_ for _ in range(d_out)]
delta = [[sum(B[i][k] * A[k][j] for k in range(r_)) for j in range(4)] for i in range(4)]
assert all(v == 0 for row in delta for v in row)
assert r_ * (d_in + d_out) == 8192 and r_ * (d_in + d_out) / (d_in * d_out) < 0.04
print("OK")
