"""Check script for M03-05. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import hashlib
import re
import shutil
import sys
import tempfile
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from ci_local import run_workflow, workflow_commands, workflow_file  # noqa: E402

PLACEHOLDER = "(write here)"
PROTECTED = {
    "tests/test_balances.py": "9c31a4644d08d9e6790e373d877cb2c241b269021053219078d4c67044e26159",
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
    "tests/test_shares.py": "994f94cb896f74138ca2991c6b9370b2b892ac8f29e791a7a7e17e71e5a8ba98",
    "tests/test_stats.py": "6a701586a9bdde253ecc0b0021fa1fc27410361f6d10ffc4305573e02cfbac19",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, name: str) -> str:
    m = re.search(rf"^##[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def log_rows(text: str) -> list[list[str]]:
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 4 or set("".join(cells)) <= set("-: ") or cells[0].lower().startswith("what i broke"):
            continue
        if any(PLACEHOLDER in c or not c for c in cells):
            continue
        rows.append(cells)
    return rows


def copy_lab(dest: Path) -> Path:
    work = dest / "lab"
    shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns(
        ".venv", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", "*.egg-info", ".git"))
    return work


def fails_after(mutator) -> bool:
    with tempfile.TemporaryDirectory() as tmp:
        work = copy_lab(Path(tmp))
        mutator(work / "src" / "tally" / "stats.py")
        results = run_workflow(work)
    return bool(results) and any(rc != 0 for _, rc in results)


def add_lint(p: Path) -> None:
    p.write_text("import os\n" + p.read_text(encoding="utf-8"), encoding="utf-8")


def add_type_error(p: Path) -> None:
    p.write_text(p.read_text(encoding="utf-8") + "\nBROKEN: int = 'text'\n", encoding="utf-8")


def break_test(p: Path) -> None:
    text = p.read_text(encoding="utf-8")
    p.write_text(text.replace("// len(expenses)", "// len(expenses) + 1"), encoding="utf-8")


def main() -> int:
    results: list[tuple[bool, str, str]] = []

    def check(ok: bool, name: str, hint: str = "") -> bool:
        results.append((ok, name, hint))
        return ok

    check(all((ROOT / k).exists() and sha256(ROOT / k) == v for k, v in PROTECTED.items()),
          "The given tests are untouched", "Restore tests/test_*.py.")

    wf = workflow_file(ROOT)
    text = wf.read_text(encoding="utf-8") if wf else ""
    check(wf is not None, "A workflow file exists in .github/workflows/",
          "Create .github/workflows/ci.yml (see the lab README).")
    on_part = re.search(r"^on:(.*?)(?=^\S)", text + "\nx", re.M | re.S)
    on_text = on_part.group(1) if on_part else ""
    on_line = re.search(r"^on:[ \t]*(\S[^\n]*)?$", text, re.M)
    on_all = on_text + (on_line.group(1) or "" if on_line else "")
    check("push" in on_all and "pull_request" in on_all and "pull_request_target" not in text,
          "It runs on push and pull_request (not pull_request_target)",
          "Add `on:` with `push` and `pull_request`. pull_request_target runs with secrets on untrusted code.")
    check(bool(re.search(r"runs-on:\s*\S+", text)), "It names a runner (runs-on)", "e.g. runs-on: ubuntu-latest")
    check(bool(re.search(r"uses:\s*actions/checkout@v\d+", text)), "It checks out the code (actions/checkout@vN)",
          "Look up the current major version in the action's README.")
    check(bool(re.search(r"uses:\s*actions/setup-python@v\d+", text)) and bool(re.search(r"python-version:", text)),
          "It sets up Python (actions/setup-python@vN with python-version)",
          "Look up the current major version in the action's README.")
    pv = re.search(r"python-version:\s*\[?\s*['\"]?(\d+)\.(\d+)", text)
    check(bool(pv) and (int(pv.group(1)), int(pv.group(2))) >= (3, 11), "The Python version is 3.11 or newer",
          "The project says requires-python >= 3.11.")
    cmds = workflow_commands(text)
    check(any("pip install" in c and "requirements.txt" in c for c in cmds), "It installs requirements.txt",
          "A step like `pip install -r requirements.txt`.")
    for tool in ("pytest", "ruff", "mypy"):
        check(any(tool in c and "pip install" not in c for c in cmds), f"It runs {tool}",
              f"Add a `run:` step that runs {tool}.")
    cheats = re.findall(r"continue-on-error|\|\|\s*(?:true|echo|:)|exit\s+0|if:\s*false", text)
    check(not cheats, "No way for a failing step to pass anyway",
          "Found: " + ", ".join(sorted(set(cheats))) + ". A gate that cannot fail is not a gate.")

    ran = run_workflow(ROOT)
    check(bool(ran) and all(rc == 0 for _, rc in ran), "Rehearsal: `python ci_local.py` passes on clean code",
          "Run `python ci_local.py` and read the failing command.")
    check(fails_after(add_lint), "Rehearsal: a lint error makes the workflow fail", "A ruff step is missing or cannot fail.")
    check(fails_after(add_type_error), "Rehearsal: a type error makes the workflow fail",
          "A mypy step is missing or cannot fail.")
    check(fails_after(break_test), "Rehearsal: a failing test makes the workflow fail",
          "A pytest step is missing or cannot fail.")

    log = ROOT / "CI_LOG.md"
    lt = log.read_text(encoding="utf-8") if log.exists() else ""
    rows = log_rows(lt)
    check(len(rows) >= 3, f"CI_LOG.md has at least 3 filled rows (found {len(rows)})",
          "Copy CI_LOG.template.md to CI_LOG.md and record three deliberate breaks.")
    joined = " ".join(" ".join(r) for r in rows).lower()
    check(any(k in joined for k in ("ruff", "lint")) and any(k in joined for k in ("mypy", "type"))
          and any(k in joined for k in ("pytest", "test")),
          "... covering a lint, a type and a test failure", "One row each: ruff, mypy, pytest.")
    check(words(section(lt, "Branch protection")) >= 20 and bool(re.search(r"required|require", section(lt, "Branch protection"), re.I)),
          "CI_LOG.md explains branch protection (required checks)",
          "At least 20 words; say that the status check must be marked required.")
    check(words(section(lt, "What CI cannot tell me")) >= 15, "CI_LOG.md says what a green run does not prove",
          "At least 15 words.")

    for ok, name, hint in results:
        print(f"{'✔' if ok else '✘'} {name}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(1 for x in results if x[0])
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
