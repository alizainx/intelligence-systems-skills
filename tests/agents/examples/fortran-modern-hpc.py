# Concept demo: column-major layout -- stride-1 along the first index.
from array import array
R, C = 4, 3
a = array("d", range(R * C))
idx = lambda i, j: i + j * R                    # Fortran a(i,j)
assert [a[idx(i, 1)] for i in range(R)] == [4.0, 5.0, 6.0, 7.0]   # one column is contiguous
assert idx(1, 0) - idx(0, 0) == 1 and idx(0, 1) - idx(0, 0) == R
print("OK")
