# Concept demo: StrictMode -- unknown names are errors, typed parameters validate before the body runs.
def invoke(name: str, count: int):
    if not isinstance(count, int) or count < 0: raise ValueError("ParameterBindingValidationException")
    return [name] * count
assert invoke("a", 2) == ["a", "a"]
try: invoke("a", -1); raise SystemExit("validation skipped")
except ValueError: pass
env = {"x": 1}
try: env["undefined_var"]; raise SystemExit("strict mode off")
except KeyError: pass
print("OK")
