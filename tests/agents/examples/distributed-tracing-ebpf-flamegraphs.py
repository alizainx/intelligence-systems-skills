# Concept demo: W3C traceparent parse/format round trip, and exact percentile from samples.
import re
tp = "00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01"
m = re.fullmatch(r"([0-9a-f]{2})-([0-9a-f]{32})-([0-9a-f]{16})-([0-9a-f]{2})", tp)
assert m and m[2] != "0" * 32 and m[3] != "0" * 16 and "-".join(m.groups()) == tp
pct = lambda xs, p: sorted(xs)[min(len(xs) - 1, int(p / 100 * len(xs)))]
lat = [10] * 990 + [500] * 10
assert pct(lat, 50) == 10 and pct(lat, 99.5) == 500 and sum(lat) / len(lat) < 20     # mean hides the tail
print("OK")
