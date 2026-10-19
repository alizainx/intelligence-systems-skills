# Concept demo: recover stack variables from [rbp-off] accesses; widest consistent access sets the size.
acc = [(-8, 8), (-8, 4), (-12, 4), (-16, 1)]
vars_ = {}
for off, size in acc: vars_[off] = max(vars_.get(off, 0), size)
assert vars_ == {-8: 8, -12: 4, -16: 1}
spans = sorted((o, o + s) for o, s in vars_.items())
assert all(a[1] <= b[0] for a, b in zip(spans, spans[1:]))     # recovered slots do not overlap
print("OK")
