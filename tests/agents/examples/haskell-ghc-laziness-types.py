# Concept demo: laziness -- infinite structures are fine until forced; strict accumulators avoid thunk build-up.
import itertools
def primes():
    seen = []
    for n in itertools.count(2):
        if all(n % p for p in seen if p * p <= n): seen.append(n); yield n
assert list(itertools.islice(primes(), 6)) == [2, 3, 5, 7, 11, 13]
acc = 0
for i in range(100_000): acc += i             # strict accumulation: no deferred chain
assert acc == 4999950000
print("OK")
