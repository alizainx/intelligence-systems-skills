#!/usr/bin/env python3
import subprocess, tempfile
from pathlib import Path


def _sanitizer_flags():
    with tempfile.TemporaryDirectory() as t:
        src = Path(t) / "p.c"
        src.write_text("int main(void){return 0;}")
        r = subprocess.run(["gcc", "-fsanitize=address,undefined", str(src), "-o", str(Path(t) / "p")], capture_output=True)
        return ["-fsanitize=address,undefined"] if r.returncode == 0 else []


SAN = _sanitizer_flags()
SRC = Path(__file__).resolve().parents[1] / "examples" / "c11_provenance_arena.c"
with tempfile.TemporaryDirectory() as td:
    bin_p = Path(td) / "test_bin"
    subprocess.run(["gcc", "-std=c11", "-O2", "-Wall", "-Wextra", "-Werror", "-Wpedantic", "-fanalyzer", *SAN, str(SRC), "-o", str(bin_p)], check=True)
    res = subprocess.run([str(bin_p)], capture_output=True, text=True, check=True)
    print(res.stdout.strip())
if not SAN:
    print("PARTIALLY VERIFIED: ASan/UBSan runtime not installed; built and ran without sanitizers")
