# Concept demo: the loop invariant a SPARK prover discharges, checked here exhaustively.
for n in range(0, 200):
    total = 0
    for i in range(0, n + 1):
        assert total == i * (i - 1) // 2          # invariant at loop head
        total += i
    assert total == n * (n + 1) // 2              # postcondition
print("OK")
