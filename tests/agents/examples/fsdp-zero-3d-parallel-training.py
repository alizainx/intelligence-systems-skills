# Concept demo: ZeRO-3 shards params+grads+optimizer 1/N per rank; pipeline 1F1B bubble = (p-1)/(m+p-1).
P = 16 * 10**9 * (2 + 2 + 12)                      # bytes: fp16 params, fp16 grads, fp32 master+m+v
per_rank = lambda n: P / n
assert per_rank(8) * 8 == P and per_rank(64) < per_rank(8) / 7.9
bubble = lambda p, m: (p - 1) / (m + p - 1)
assert bubble(4, 4) == 3 / 7 and bubble(4, 64) < 0.05
shards = [list(range(i, 64, 8)) for i in range(8)]
assert sorted(sum(shards, [])) == list(range(64)) # all-gather reconstructs every element exactly once
print("OK")
