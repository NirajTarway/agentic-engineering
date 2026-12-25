"""Check script for M01-01. Standard library only (pytest must be installed).

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import ast
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PLACEHOLDER = "(write here)"

# SHA-256 (line endings normalised) of files you must not edit.
PROTECTED = {
    "tests/test_essentials.py": "7156403bf7e050b06ac35c18f3a93fe3c6ab68829479a45af2ff3680640c8c36",
    "broken/a_keyerror.py": "3360e98304a9b09fe38f2c051370862124e3ffe267c969788bd9e54dc1a19508",
    "broken/b_typeerror.py": "ba03f89be069a5c440671f2065766579e16da03560c7b7c8661b55288951d0a3",
    "broken/c_chained.py": "1e4e082d20d1e9259a32a35768da856735d322373f8eed4ea78584cc41e0e95c",
}
FUNCTIONS = ["clean_names", "word_counts", "parse_amount", "format_cents", "Ledger",
             "chunk", "safe_int", "read_lines", "group_by", "add_tag"]
SCRIPTS = ["a_keyerror.py", "b_typeerror.py", "c_chained.py"]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, heading: str) -> str | None:
    m = re.search(rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)", text,
                  flags=re.MULTILINE | re.DOTALL)
    return None if not m else m.group(1)


def real_traceback(script: str) -> dict[str, str]:
    """Run a broken script and read what Python reports: last exception, its line and function, root exception."""
    proc = subprocess.run([sys.executable, str(ROOT / "broken" / script)], capture_output=True, text=True, timeout=30)
    err = proc.stderr
    excs = re.findall(r"^([A-Za-z_][\w.]*(?:Error|Exception)):", err, flags=re.MULTILINE)
    frames = re.findall(rf'File ".*{re.escape(script)}", line (\d+), in (\S+)', err)
    last_line, last_func = frames[-1] if frames else ("?", "?")
    return {"exception": excs[-1] if excs else "?", "root": excs[0] if excs else "?",
            "line": last_line, "function": last_func}


def parse_table(text: str) -> dict[str, list[str]]:
    rows: dict[str, list[str]] = {}
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if cells and cells[0].endswith(".py"):
            rows[cells[0]] = cells
    return rows


def main() -> int:
    results: list[tuple[bool, str, str]] = []

    def add(ok: bool, name: str, hint: str = "") -> None:
        results.append((bool(ok), name, hint))

    # 1-2 protected files
    for rel, digest in PROTECTED.items():
        path = ROOT / rel
        add(path.exists() and sha256(path) == digest, f"{rel} is unchanged",
            "restore it from the original lab: the tests and the broken scripts are fixed")

    # 3 tests
    proc = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
                          cwd=ROOT, capture_output=True, text=True)
    tail = (proc.stdout.strip().splitlines() or ["(no output)"])[-1]
    add(proc.returncode == 0, "all tests pass", tail)

    # 4-7 source checks
    src_path = ROOT / "src" / "essentials.py"
    source = src_path.read_text(encoding="utf-8")
    tree = ast.parse(source)
    defs = {n.name: n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
    add("NotImplementedError" not in source, "no NotImplementedError left in src/essentials.py",
        "replace every stub with a real body")
    chunk = defs.get("chunk")
    add(chunk is not None and any(isinstance(n, (ast.Yield, ast.YieldFrom)) for n in ast.walk(chunk)),
        "chunk is a generator (uses yield)", "use `yield` inside chunk instead of building one big list")
    tag = defs.get("add_tag")
    bad_default = tag is None or "NotImplementedError" in ast.unparse(tag) or any(isinstance(d, (ast.List, ast.Dict, ast.Set)) for d in tag.args.defaults + tag.args.kw_defaults if d)
    add(not bad_default, "add_tag has no mutable default argument",
        "default to None and create the list inside the function")
    rl = defs.get("read_lines")
    add(rl is not None and "NotImplementedError" not in ast.unparse(rl) and ("With" in {type(n).__name__ for n in ast.walk(rl)} or "read_text" in ast.unparse(rl)),
        "read_lines closes the file (with block or read_text)", "use `with path.open(...)` or path.read_text()")

    # 8-10 ESSENTIALS.md
    ess = ROOT / "ESSENTIALS.md"
    if not ess.exists():
        add(False, "ESSENTIALS.md exists", "copy ESSENTIALS.template.md to ESSENTIALS.md and explain each function")
        add(False, "ESSENTIALS.md: every function explained (20+ words each)", "")
        add(False, "ESSENTIALS.md: explanations are in your own words (no code, no copied lines)", "")
    else:
        text = ess.read_text(encoding="utf-8")
        add(True, "ESSENTIALS.md exists")
        short = [f for f in FUNCTIONS if words(section(text, f) or "") < 20]
        add(not short, "ESSENTIALS.md: every function explained (20+ words each)",
            "missing or short: " + ", ".join(short))
        code_lines = {ln.strip() for ln in source.splitlines() if len(ln.strip()) >= 25 and not ln.strip().startswith(("#", '"""'))}
        copied = [ln for ln in code_lines if ln in text]
        add("```" not in text and not copied, "ESSENTIALS.md: explanations are in your own words (no code, no copied lines)",
            "explain in sentences; do not paste code" + (f" (found: {copied[0][:40]}...)" if copied else ""))

    # 11-14 TRACEBACKS.md
    tb = ROOT / "TRACEBACKS.md"
    rows = parse_table(tb.read_text(encoding="utf-8")) if tb.exists() else {}
    add(tb.exists(), "TRACEBACKS.md exists", "copy TRACEBACKS.template.md to TRACEBACKS.md")
    for script in SCRIPTS:
        real = real_traceback(script)
        cells = rows.get(script)
        ok = bool(cells) and len(cells) >= 5 and cells[1] == real["exception"] and cells[2] == real["line"] \
            and cells[3] == real["function"] and cells[4] == real["root"] and len(cells) > 5 and words(cells[5]) >= 4
        add(ok, f"TRACEBACKS.md: {script} row is right",
            "columns: script | last exception | line it was raised on | function | root-cause exception | one-line fix (4+ words). "
            "Run the script and read the traceback from the bottom up")

    print("\nM01-01 check\n" + "-" * 40)
    for ok, name, hint in results:
        print(("✔ " if ok else "✘ ") + name)
        if not ok and hint:
            print("    hint:", hint)
    passed = sum(ok for ok, _, _ in results)
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
