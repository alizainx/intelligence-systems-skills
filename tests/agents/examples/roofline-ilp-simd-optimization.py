# Concept demo: roofline -- attainable = min(peak, AI * BW); classify kernels and find the ridge point.
peak, bw = 1000.0, 100.0                           # GFLOP/s, GB/s
roof = lambda ai: min(peak, ai * bw)
ridge = peak / bw
dot_ai = 2 / 16                                    # 2 flops per 16 bytes (two f64 loads)
gemm_ai = lambda n: 2 * n ** 3 / (3 * 8 * n * n)
assert ridge == 10.0 and roof(dot_ai) < peak * 0.02                 # dot product: memory bound
assert gemm_ai(512) > ridge and roof(gemm_ai(512)) == peak          # large GEMM: compute bound
print("OK")
