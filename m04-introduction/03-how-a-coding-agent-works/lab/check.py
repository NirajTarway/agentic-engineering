"""Check script for M04-03. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.

NOTE: this script imports the files in runs/ (in a separate Python process
with a 10-second limit) to compare them. Those files are agent-written code:
read them before you run this.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

PROTECTED = {
    "src/tally/__init__.py": "8cdb3af0e2fae3d67f4c453fd0e54afb353ebf0b0a4dc1e23168197e1d560dc4",
    "src/tally/cli.py": "37a40cb90bf4a62887dc0d4b26beac8b5675148dd7f47a85b83064613abf3045",
    "src/tally/expenses.py": "01c6f4742aec032810ad273ff6d46c2840e58832fc1720701eb56da870408b6c",
    "tests/test_amounts.py": "c4f62ee4f41fdead07d680b711f41834664cb62a6bfef4ea28b7e76593e7822e",
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
}

RUNS = ["run1.py", "run2.py", "run3.py", "run4_overloaded.py"]
CORE_OK = [("12.50", 1250), ("$3", 300), (" 7.5 ", 750), ("0.05", 5)]
CORE_ERR = ["abc", ""]
PROBES = ["1,000.50", "12,50", "-5", "1e3", "3.456", "$ 3"]  # NOT in the tests: runs may differ here

PROBE_CODE = r"""
import importlib.util, json, sys
spec = importlib.util.spec_from_file_location("candidate", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
f = mod.parse_amount
def call(x):
    try:
        return repr(f(x))
    except ValueError:
        return "ValueError"
    except Exception as e:
        return "crash:" + type(e).__name__
cases = json.loads(sys.argv[2])
print(json.dumps({x: call(x) for x in cases}))
"""

SECTIONS = [("Run 1", 15), ("Run 2", 15), ("Run 3", 15), ("Overloaded run", 15),
            ("What varied", 20), ("What stayed the same", 10), ("What I keep and why", 15)]
PLACEHOLDER = "(write here)"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, heading: str) -> str | None:
    m = re.search(rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)", text,
                  flags=re.MULTILINE | re.DOTALL | re.IGNORECASE)
    return None if not m else m.group(1)


def probe(path: Path, cases: list[str]) -> dict[str, str] | None:
    """Run parse_amount from `path` on each case, in a separate isolated process."""
    try:
        p = subprocess.run([sys.executable, "-I", "-c", PROBE_CODE, str(path), json.dumps(cases)],
                           capture_output=True, text=True, timeout=10)
        return json.loads(p.stdout) if p.returncode == 0 else None
    except (subprocess.TimeoutExpired, json.JSONDecodeError):
        return None


def core_score(out: dict[str, str]) -> int:
    ok = sum(out.get(t) == repr(c) for t, c in CORE_OK)
    return ok + sum(out.get(t) == "ValueError" for t in CORE_ERR)


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles may not print ✔/✘
    except (AttributeError, ValueError):
        pass
    results: list[tuple[bool, str, str]] = []
    add = lambda ok, label, hint="": results.append((bool(ok), label, hint))

    proc = subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=ROOT, capture_output=True, text=True)
    add(proc.returncode == 0, "tests pass for the version you kept (src/tally/amounts.py)",
        "keep one run: copy its amounts.py to src/tally/amounts.py, then `pytest`")
    bad = [r for r, d in PROTECTED.items() if not (ROOT / r).exists() or sha256(ROOT / r) != d]
    add(not bad, "existing code and tests unchanged", f"restore: {', '.join(bad)}" if bad else "")

    table: dict[str, dict[str, str]] = {}
    cases = [t for t, _ in CORE_OK] + CORE_ERR + PROBES
    for name in RUNS:
        path = ROOT / "runs" / name
        if not path.exists() or not path.read_text(encoding="utf-8").strip():
            add(False, f"runs/{name} saved", f"copy the agent's amounts.py to runs/{name}")
            continue
        out = probe(path, cases)
        add(out is not None, f"runs/{name} loads and defines parse_amount",
            "the file must import cleanly and define parse_amount(text)")
        if out is not None:
            table[name] = out

    obs = ROOT / "OBSERVATIONS.md"
    if not obs.exists():
        add(False, "OBSERVATIONS.md exists", "copy OBSERVATIONS.template.md to OBSERVATIONS.md")
    else:
        text = obs.read_text(encoding="utf-8")
        for heading, minimum in SECTIONS:
            body = section(text, heading)
            n = words(body) if body is not None else 0
            add(n >= minimum, f'OBSERVATIONS.md: "{heading}" ({n} words, need {minimum})',
                f'write what you saw under "## {heading}"; be concrete (file names, inputs, outputs)')

    print("\nM04-03 check\n" + "-" * 40)
    for ok, label, hint in results:
        print(f"{'✔' if ok else '✘'} {label}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(ok for ok, _, _ in results)
    print("-" * 40 + f"\nScore: {passed}/{len(results)}")

    if table:  # information for your observations, not part of the score
        print("\nWhat each run does (not scored: this is your evidence):")
        print(f"  clear cases passed (of {len(CORE_OK) + len(CORE_ERR)}): " + ", ".join(f"{n}={core_score(o)}" for n, o in table.items()))
        width = max(len(repr(c)) for c in PROBES) + 2
        print("  " + "input".ljust(width) + "".join(n.replace('.py', '').ljust(18) for n in table))
        for c in PROBES:
            print("  " + repr(c).ljust(width) + "".join(table[n].get(c, "?").ljust(18) for n in table))
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
