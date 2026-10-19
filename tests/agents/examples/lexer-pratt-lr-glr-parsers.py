import re
def parse(src):
    toks = re.findall(r"\d+|[-+*/^()]", src); i = 0
    bp = {"+": (1, 2), "-": (1, 2), "*": (3, 4), "/": (3, 4), "^": (6, 5)}
    def expr(min_bp):
        nonlocal i
        t = toks[i]; i += 1
        if t == "(": lhs = expr(0); i += 1
        elif t == "-": lhs = -expr(5)
        else: lhs = int(t)
        while i < len(toks) and toks[i] in bp and bp[toks[i]][0] >= min_bp:
            op = toks[i]; i += 1; r = expr(bp[op][1])
            lhs = {"+": lhs + r, "-": lhs - r, "*": lhs * r, "/": lhs // r, "^": lhs ** r}[op]
        return lhs
    return expr(0)
assert parse("1+2*3") == 7 and parse("2^3^2") == 512 and parse("(1+2)*3") == 9 and parse("10-4-3") == 3
print("OK")
