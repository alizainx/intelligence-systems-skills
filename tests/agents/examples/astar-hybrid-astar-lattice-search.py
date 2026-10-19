import heapq, random
from collections import deque
r = random.Random(3); N = 20
g = [[r.random() < 0.25 for _ in range(N)] for _ in range(N)]; g[0][0] = g[N-1][N-1] = False
def nb(p):
    for d in ((1,0),(-1,0),(0,1),(0,-1)):
        q = (p[0]+d[0], p[1]+d[1])
        if 0 <= q[0] < N and 0 <= q[1] < N and not g[q[0]][q[1]]: yield q
def bfs():
    d = {(0,0): 0}; Q = deque([(0,0)])
    while Q:
        p = Q.popleft()
        for q in nb(p):
            if q not in d: d[q] = d[p] + 1; Q.append(q)
    return d.get((N-1, N-1))
def astar():
    h = lambda p: abs(p[0]-N+1) + abs(p[1]-N+1)       # admissible, consistent
    best = {(0,0): 0}; pq = [(h((0,0)), 0, (0,0))]
    while pq:
        _, c, p = heapq.heappop(pq)
        if p == (N-1, N-1): return c
        for q in nb(p):
            if c + 1 < best.get(q, 1e9): best[q] = c + 1; heapq.heappush(pq, (c + 1 + h(q), c + 1, q))
assert astar() == bfs()
print("OK")
