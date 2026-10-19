# Concept demo: Span<T> slices alias the buffer (zero-copy).
buf = bytearray(b"hello world")
view = memoryview(buf)[6:]
view[0] = ord("W")
assert bytes(buf) == b"hello World"             # write through the slice hit the original
assert view.obj is buf
print("OK")
