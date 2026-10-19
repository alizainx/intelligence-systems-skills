from itertools import combinations
n = 5
q = n // 2 + 1
# any two majority quorums intersect -> two leaders in one term are impossible
assert all(set(a) & set(b) for a in combinations(range(n), q) for b in combinations(range(n), q))
# a minority can never form a quorum
assert not any(len(s) >= q for s in combinations(range(n), q - 1))
print("OK")
