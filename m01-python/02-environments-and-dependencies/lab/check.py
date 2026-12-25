"""Check script for M01-02. Standard library only.

Run from the lab folder:  python check.py
It checks RESULTS (an environment, a declared dependency, a lock or pin file), not which tool made them:
uv or python -m venv + pip both pass.
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import hashlib
import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PLACEHOLDER = "(write here)"
PROTECTED = {
    "tests/test_format.py": "45c45b1417c1daa5156dafc897252f0e19bd744a5ea82b122c0be34a92afb8ec",
    "src/tally/format.py": "e40aed3a05c3f6667e997ca013378befbc9661ff53f8b97d1f0e49bc858f57cc",
    "packages/tallyfmt-1.0/tallyfmt/__init__.py": "218fb14a9fdf38e0a6a1458463e7ab40b6d02c2d2846b823871091969c89d1dd",
    "packages/tallyfmt-2.0/tallyfmt/__init__.py": "f740a06f5ad6067837eb49ecf4cd4485d34604cf2e45d20fd447c955f856ec61",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, heading: str) -> str | None:
    m = re.search(rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)", text, flags=re.MULTILINE | re.DOTALL)
    return None if not m else m.group(1)


def venv_python() -> Path | None:
    for rel in (".venv/Scripts/python.exe", ".venv/bin/python"):
        if (ROOT / rel).exists():
            return ROOT / rel
    return None


def run(py: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([str(py), *args], cwd=ROOT, capture_output=True, text=True, timeout=120)


def main() -> int:
    results: list[tuple[bool, str, str]] = []

    def add(ok: bool, name: str, hint: str = "") -> None:
        results.append((bool(ok), name, hint))

    add(all((ROOT / r).exists() and sha256(ROOT / r) == d for r, d in PROTECTED.items()),
        "the test, tally/format.py and both tallyfmt packages are unchanged",
        "restore them from the original lab: you fix the ENVIRONMENT and the declaration, not the code")

    py = venv_python()
    add((ROOT / ".venv" / "pyvenv.cfg").exists() and py is not None, "a virtual environment exists in .venv",
        "create one: `uv venv` (or `python -m venv .venv`)")
    if py is not None:
        ver = run(py, "-c", "import sys; print(sys.version_info >= (3, 11))")
        add(ver.stdout.strip() == "True", "the environment uses Python 3.11 or newer", "recreate it with a newer Python")
        meta = run(py, "-c", "import importlib.metadata as m; print(m.version('tallyfmt'))")
        installed = meta.stdout.strip()
        major = int(installed.split(".")[0]) if installed[:1].isdigit() else 0
        add(major >= 2, "tallyfmt 2 or newer is installed in the environment",
            f"found: {installed or 'not installed'}. tally needs tallyfmt.money(), added in 2.0")
        out = run(py, "-m", "tally", "1250")
        add(out.stdout.strip() == "$12.50", "python -m tally 1250 prints $12.50 inside the environment",
            (out.stderr.strip().splitlines() or [out.stdout.strip()])[-1])
        pt = run(py, "-m", "pytest", "-q", "-p", "no:cacheprovider")
        add(pt.returncode == 0, "pytest passes inside the environment",
            (pt.stdout.strip().splitlines() or [pt.stderr.strip()[-80:]])[-1])
    else:
        for name in ("the environment uses Python 3.11 or newer", "tallyfmt 2 or newer is installed in the environment",
                     "python -m tally 1250 prints $12.50 inside the environment", "pytest passes inside the environment"):
            add(False, name, "needs the .venv first")

    # the global interpreter running this script must not have been polluted
    in_venv = sys.prefix != sys.base_prefix
    if in_venv:
        add(True, "the global Python was not polluted (you run check.py inside a venv)")
    else:
        glob = subprocess.run([sys.executable, "-c", "import tallyfmt"], cwd=ROOT / "tests", capture_output=True)
        add(glob.returncode != 0, "the global Python was not polluted (tallyfmt is not installed there)",
            "you installed into the global Python. Uninstall it (`pip uninstall tallyfmt tally`) and use the venv")

    try:
        meta_toml = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        deps = meta_toml.get("project", {}).get("dependencies", [])
    except Exception:
        deps = []
    add(any(re.match(r"tallyfmt\b", d) for d in deps), "pyproject.toml declares tallyfmt as a dependency",
        "`uv add ./packages/tallyfmt-2.0` writes it for you; with pip, add it under [project] dependencies")
    lock = ROOT / "uv.lock"
    req = ROOT / "requirements.txt"
    pinned = (lock.exists() and "tallyfmt" in lock.read_text(encoding="utf-8")) or \
             (req.exists() and re.search(r"tallyfmt", req.read_text(encoding="utf-8")) is not None)
    add(pinned, "the exact versions are recorded (uv.lock, or a tallyfmt line in requirements.txt)",
        "run `uv lock` (or `uv add`), or write the line `./packages/tallyfmt-2.0` into requirements.txt")
    gi = ROOT / ".gitignore"
    add(gi.exists() and ".venv" in gi.read_text(encoding="utf-8"), ".gitignore keeps .venv out of git", "add `.venv/` to .gitignore")

    notes = ROOT / "ENV_NOTES.md"
    if not notes.exists():
        add(False, "ENV_NOTES.md exists", "copy ENV_NOTES.template.md to ENV_NOTES.md and fill it in")
        add(False, "ENV_NOTES.md: the interpreter path points into .venv", "")
        add(False, "ENV_NOTES.md: why not global is explained", "")
        add(False, "ENV_NOTES.md: what I installed and why", "")
    else:
        text = notes.read_text(encoding="utf-8")
        add(True, "ENV_NOTES.md exists")
        interp = section(text, "Which interpreter") or ""
        add(".venv" in interp, "ENV_NOTES.md: the interpreter path points into .venv",
            "paste the output of: .venv/Scripts/python -c \"import sys; print(sys.executable)\"")
        why = section(text, "Why not global") or ""
        hits = [k for k in ("version", "conflict", "break", "other project", "isolat", "reproduc") if k in why.lower()]
        add(words(why) >= 20 and len(hits) >= 2, "ENV_NOTES.md: why not global is explained (20+ words, with the reasons)",
            "say what can go wrong when projects share one Python: versions, conflicts, breaking other projects")
        what = section(text, "What I installed and why") or ""
        add(words(what) >= 15 and "tallyfmt" in what, "ENV_NOTES.md: what I installed and why (names tallyfmt)",
            "say which packages and versions you installed, and why version 2")

    print("\nM01-02 check\n" + "-" * 40)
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
