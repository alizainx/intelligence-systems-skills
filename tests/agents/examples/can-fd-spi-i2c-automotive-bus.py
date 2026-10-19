# Concept demo: CAN-FD DLC->bytes mapping and bitwise arbitration (lowest ID wins).
dlc = {i: i for i in range(9)} | {9: 12, 10: 16, 11: 20, 12: 24, 13: 32, 14: 48, 15: 64}
assert dlc[9] == 12 and dlc[15] == 64
def arbitrate(ids, bits=11):
    alive = set(ids)
    for b in range(bits - 1, -1, -1):
        dominant = {i for i in alive if not (i >> b) & 1}
        if dominant: alive = dominant                    # recessive senders drop out
    return alive
assert arbitrate([0x123, 0x0F0, 0x7FF]) == {0x0F0}
print("OK")
