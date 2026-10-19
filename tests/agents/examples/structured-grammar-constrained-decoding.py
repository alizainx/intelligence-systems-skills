# Concept demo: token bitmask from a DFA -- only tokens keeping the output a valid prefix of the language are allowed.
import re
vocab = ["{", "}", '"a"', ":", "1", "x", ",", '"b"']
valid_prefix = lambda s: re.fullmatch(r'\{("a":1(,"b":1)?)?\}?', s.replace(" ", "")) is not None or re.fullmatch(r'\{("a"(:(1(,("b"(:1?)?)?)?)?)?)?', s) is not None
mask = lambda cur: [t for t in vocab if valid_prefix(cur + t)]
assert "x" not in mask("{") and '"a"' in mask("{") and "}" in mask("{")
assert mask('{"a"') == [":"]
print("OK")
