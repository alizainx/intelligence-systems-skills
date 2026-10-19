# Concept demo: Ada-style range subtype -- out-of-domain values cannot be represented.
class Voltage_mV(int):
    def __new__(cls, v):
        if not 0 <= v <= 5000: raise ValueError("Constraint_Error")
        return super().__new__(cls, v)
assert Voltage_mV(5000) == 5000
for bad in (-1, 5001):
    try: Voltage_mV(bad); raise SystemExit("range check missing")
    except ValueError: pass
print("OK")
