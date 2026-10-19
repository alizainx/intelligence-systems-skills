# Concept demo: microstrip Z0 (IPC-2141) falls as the trace widens; a 90-degree loop-area ratio shows why return paths matter.
import math
Z0 = lambda er, h, w, t: 87 / math.sqrt(er + 1.41) * math.log(5.98 * h / (0.8 * w + t))
z_narrow, z_wide = Z0(4.3, 0.2, 0.2, 0.035), Z0(4.3, 0.2, 0.4, 0.035)
assert 40 < z_wide < z_narrow < 120
loop = lambda gap: 0.05 * gap                      # loop area ~ length * height of return path
assert abs(loop(10) / loop(0.2) - 50) < 1e-9
print("OK")
