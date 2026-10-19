# Concept demo: NVIC priority grouping -- split of preempt/sub bits within the implemented bits.
def split(prio, implemented_bits, group_preempt_bits):
    shift = 8 - implemented_bits
    v = prio >> shift
    sub_bits = implemented_bits - group_preempt_bits
    return v >> sub_bits, v & ((1 << sub_bits) - 1)
assert split(0b10100000, 4, 3) == (0b101, 0)
assert split(0b10110000, 4, 3) == (0b101, 1)
# a handler may preempt only if its preempt level is numerically lower
assert split(0x20, 4, 4)[0] < split(0x40, 4, 4)[0]
print("OK")
