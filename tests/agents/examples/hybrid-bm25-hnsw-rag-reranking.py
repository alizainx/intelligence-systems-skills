import math
docs = ["rust ownership borrow checker", "raft consensus leader election", "bm25 ranking inverted index", "kalman filter state estimation"]
tok = [d.split() for d in docs]; N = len(docs); avg = sum(map(len, tok)) / N
def bm25(q, i, k1=1.5, b=0.75):
    s = 0
    for w in q.split():
        n = sum(w in t for t in tok); idf = math.log((N - n + .5) / (n + .5) + 1)
        f = tok[i].count(w); s += idf * f * (k1 + 1) / (f + k1 * (1 - b + b * len(tok[i]) / avg))
    return s
rank = lambda q: max(range(N), key=lambda i: bm25(q, i))
assert rank("raft leader") == 1 and rank("inverted index") == 2 and rank("borrow") == 0
print("OK")
