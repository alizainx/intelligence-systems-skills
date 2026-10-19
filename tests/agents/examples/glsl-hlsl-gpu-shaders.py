# Concept demo: std140 layout -- vec3 aligns to 16 bytes, scalars to 4; computed offsets.
def layout(members):
    off, out = 0, {}
    for name, (size, align) in members:
        off = (off + align - 1) // align * align; out[name] = off; off += size
    return out, (off + 15) // 16 * 16
T = {"float": (4, 4), "vec3": (12, 16), "vec4": (16, 16)}
offs, total = layout([("a", T["float"]), ("b", T["vec3"]), ("c", T["float"])])
assert offs == {"a": 0, "b": 16, "c": 28} and total == 32
print("OK")
