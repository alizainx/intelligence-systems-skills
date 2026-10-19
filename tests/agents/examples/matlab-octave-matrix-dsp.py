# Concept demo: implicit expansion (broadcast) of a column against a row.
col, row = [[1], [2], [3]], [10, 20]
out = [[c[0] + r for r in row] for c in col]
assert out == [[11, 21], [12, 22], [13, 23]]
# moving average via convolution equals direct window mean
x = [1, 2, 3, 4, 5, 6]
ma = [sum(x[i:i + 3]) / 3 for i in range(len(x) - 2)]
assert ma == [2, 3, 4, 5]
print("OK")
