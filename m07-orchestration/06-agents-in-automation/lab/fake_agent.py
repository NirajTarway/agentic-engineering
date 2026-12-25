"""A stand-in for a real command-line agent, so this lab needs no account, key or network.

It reads a prompt and a diff on standard input and prints a short "review". It is deliberately simple:
it spots two patterns by text matching and cannot understand logic. A real agent will do better and worse.
Set FAKE_FAIL=1 to make it fail with exit code 3. Standard library only.
"""
from __future__ import annotations

import os
import sys

if os.environ.get("FAKE_FAIL"):
    print("fake agent: simulated failure", file=sys.stderr)
    sys.exit(3)

text = sys.stdin.read()
added = [ln[1:].strip() for ln in text.splitlines() if ln.startswith("+") and not ln.startswith("+++")]
print("# Review (fake agent)")
print(f"received_bytes={len(text.encode('utf-8'))}")
print(f"added_lines={len(added)}")
print(f"has_severity_instruction={'severity' in text.lower()}")
print()
n = 0
for ln in added:
    if "shell=True" in ln:
        n += 1
        print(f"- [high] shell=True with a command string: {ln}")
    if ln.startswith("except") and ("Exception" in ln or ln.rstrip(":") == "except"):
        n += 1
        print(f"- [medium] broad except: {ln}")
if n == 0:
    print("no findings")
