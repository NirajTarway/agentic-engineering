"""Check script for M01-04. Standard library only (pytest and mypy must be installed).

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
SRC = ROOT / "src" / "ledgerlab" / "ledger.py"
PLACEHOLDER = "(write here)"
PROTECTED = {"tests/test_ledger.py": "a457c29fe081e180e53a04fa0081ceadd5d9e29f3b675ddb76ee7381d5710f56"}
LEGACY_TYPING = {"List", "Dict", "Optional", "Union", "Tuple", "Set", "FrozenSet"}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, heading: str) -> str | None:
    m = re.search(rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)", text, flags=re.MULTILINE | re.DOTALL)
    return None if not m else m.group(1)


def run(args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True, timeout=300)


def main() -> int:
    results: list[tuple[bool, str, str]] = []

    def add(ok: bool, name: str, hint: str = "") -> None:
        results.append((bool(ok), name, hint))

    add(all((ROOT / r).exists() and sha256(ROOT / r) == d for r, d in PROTECTED.items()),
        "tests/test_ledger.py is unchanged (it is the spec)", "restore the original test file")

    pt = run(["-m", "pytest", "-q", "-p", "no:cacheprovider"])
    add(pt.returncode == 0, "all tests pass", (pt.stdout.strip().splitlines() or ["(no output)"])[-1])

    my = run(["-m", "mypy", "-p", "ledgerlab"])
    last = (my.stdout.strip().splitlines() or [my.stderr.strip()[-100:] or "(no output)"])[-1]
    add(my.returncode == 0, "mypy --strict finds no problems (settings are in pyproject.toml)", last)

    text = SRC.read_text(encoding="utf-8")
    tree = ast.parse(text)

    funcs = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    missing = []
    for f in funcs:
        args = f.args.posonlyargs + f.args.args + f.args.kwonlyargs
        if f.args.vararg: args.append(f.args.vararg)
        if f.args.kwarg: args.append(f.args.kwarg)
        bare = [a.arg for a in args if a.annotation is None and a.arg not in ("self", "cls")]
        if bare or f.returns is None:
            missing.append(f.name)
    add(bool(funcs) and not missing, "every function has all parameter and return annotations",
        "not fully annotated: " + ", ".join(missing))

    imported_any = any(isinstance(n, ast.ImportFrom) and n.module == "typing" and any(a.name in ("Any", "cast") for a in n.names)
                       for n in ast.walk(tree))
    add("type: ignore" not in text and not imported_any, "no escape hatches: no Any, no cast, no `# type: ignore`",
        "fix the types instead of silencing the checker")

    old_typing = [a.name for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module == "typing"
                  for a in n.names if a.name in LEGACY_TYPING]
    add(not old_typing, "modern type syntax (list[int], X | None), not typing.List/Dict/Optional",
        "replace: " + ", ".join(old_typing))

    classes = {n.name: n for n in ast.walk(tree) if isinstance(n, ast.ClassDef)}
    entry = classes.get("Entry")
    frozen = False
    if entry:
        for d in entry.decorator_list:
            if isinstance(d, ast.Call) and getattr(d.func, "id", getattr(d.func, "attr", "")) == "dataclass":
                frozen = any(k.arg == "frozen" and getattr(k.value, "value", False) is True for k in d.keywords)
    add(frozen, "Entry is a frozen dataclass", "use @dataclass(frozen=True)")
    kind = classes.get("Kind")
    add(kind is not None and any(getattr(b, "id", getattr(b, "attr", "")) in ("Enum", "StrEnum") for b in kind.bases),
        "Kind is an Enum", "class Kind(Enum) with EXPENSE and PAYMENT")

    no_os = not any((isinstance(n, ast.Import) and any(a.name == "os" for a in n.names)) or
                    (isinstance(n, ast.ImportFrom) and n.module in ("os", "os.path")) for n in ast.walk(tree))
    uses_path = any(isinstance(n, ast.ImportFrom) and n.module == "pathlib" for n in ast.walk(tree))
    add(no_os and uses_path, "paths use pathlib, not os / os.path", "import Path from pathlib and use path.exists() / path.open()")

    prints = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "print"]
    uses_logging = "getLogger" in text
    add(not prints and uses_logging, "the library logs with logging, not print", "use logging.getLogger(__name__).warning(...)")

    pct = [n for n in ast.walk(tree) if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Mod)
           and isinstance(n.left, ast.Constant) and isinstance(n.left.value, str)]
    add(not pct, "strings use f-strings, not % formatting", "found % formatting")

    by_name = {f.name: f for f in funcs}
    total_ret = ast.unparse(by_name["total"].returns) if "total" in by_name and by_name["total"].returns else ""
    find_ret = ast.unparse(by_name["find"].returns) if "find" in by_name and by_name["find"].returns else ""
    add(total_ret == "int", "total is declared to return int (cents are whole numbers), not float",
        f"found: {total_ret or 'nothing'}")
    add(find_ret.replace(" ", "") in ("Entry|None", "None|Entry"), "find is declared to return Entry | None",
        f"found: {find_ret or 'nothing'}")

    notes = ROOT / "TYPES.md"
    if not notes.exists():
        for n in ("TYPES.md exists", "TYPES.md: why find returns Entry | None", "TYPES.md: why total returns int",
                  "TYPES.md: why Kind is an Enum"):
            add(False, n, "copy TYPES.template.md to TYPES.md" if n.endswith("exists") else "")
    else:
        t = notes.read_text(encoding="utf-8")
        add(True, "TYPES.md exists")
        for heading, keys in (("Why find returns Entry | None", ("none", "missing", "not found", "no entry", "caller")),
                              ("Why total returns int", ("float", "cents", "exact", "rounding", "whole")),
                              ("Why Kind is an Enum", ("typo", "invalid", "only", "fixed", "mistake", "choices", "allowed"))):
            body = section(t, heading) or ""
            hit = [k for k in keys if k in body.lower()]
            add(words(body) >= 15 and len(hit) >= 1, f"TYPES.md: {heading} (15+ words, with the reason)",
                "explain the reason in your own words, naming what could go wrong without it")

    print("\nM01-04 check\n" + "-" * 40)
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
