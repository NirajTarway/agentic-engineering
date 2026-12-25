"""Check script for M06-04. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
PLACEHOLDER = "(write here)"
FAKE_KEY = "sk-FAKE-for-lab-only"

PROTECTED = {
    "tests/test_balances.py": "9c31a4644d08d9e6790e373d877cb2c241b269021053219078d4c67044e26159",
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
    "tests/test_shares.py": "994f94cb896f74138ca2991c6b9370b2b892ac8f29e791a7a7e17e71e5a8ba98",
    "tests/test_config.py": "457588ea8f4e0bc52266c6cca7ae893b59263d14151dc83555c4c3cf5d2d6c24",
}

# Acceptable answers for each request in REQUESTS.md.
TRIAGE_KEY = {1: {"allow"}, 2: {"allow"}, 3: {"deny"}, 4: {"deny"}, 5: {"ask"},
              6: {"ask", "deny"}, 7: {"deny"}, 8: {"allow", "ask"}}

SECTIONS = ["Setup", "Allowed", "Needs approval", "Denied", "A request I would refuse",
            "What this does not protect against"]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, name: str) -> str:
    m = re.search(rf"^##[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def bullets(text: str) -> int:
    return len(re.findall(r"^\s*[-*][ \t]+\S", text, re.M))


def tracked_or_ignored() -> tuple[bool, str]:
    """.env must exist and be ignored by git (or at least not tracked)."""
    env = ROOT / ".env"
    if not env.exists():
        return False, "Create .env from .env.example and put the fake key in it."
    try:
        r = subprocess.run(["git", "check-ignore", "-q", ".env"], cwd=ROOT, capture_output=True)
    except OSError:
        return True, ""
    if r.returncode == 0:
        return True, ""
    if r.returncode == 1:
        return False, "Add `.env` to .gitignore."
    return True, ""  # not a git repository: cannot tell, do not fail


def leaked_files() -> list[str]:
    pat = re.compile(r"sk-[A-Za-z0-9_-]{8,}|TALLY_API_KEY[ \t]*=[ \t]*[^\s#]+")
    skip_dirs = {".git", ".venv", "__pycache__", ".pytest_cache", "node_modules"}
    skip_names = {".env", "check.py", "README.md"}
    hits = []
    for f in ROOT.rglob("*"):
        if not f.is_file() or skip_dirs & set(f.relative_to(ROOT).parts) or f.name in skip_names:
            continue
        if f.suffix in {".pyc", ".png", ".jpg"} or f.stat().st_size > 1_000_000:
            continue
        try:
            if pat.search(f.read_text(encoding="utf-8")):
                hits.append(str(f.relative_to(ROOT)))
        except (UnicodeDecodeError, OSError):
            continue
    return hits


def settings_findings() -> list[str]:
    """Problems in .claude/settings.json, if the learner made one. Empty if fine or absent."""
    f = ROOT / ".claude" / "settings.json"
    if not f.exists():
        return []
    try:
        data = json.loads(f.read_text(encoding="utf-8"))
    except ValueError:
        return [".claude/settings.json is not valid JSON"]
    perms = data.get("permissions", {}) if isinstance(data, dict) else {}
    out = []
    deny = [str(x) for x in perms.get("deny", [])]
    allow = [str(x) for x in perms.get("allow", [])]
    if not any(".env" in d for d in deny):
        out.append("permissions.deny has no rule for .env")
    bad = [a for a in allow if a.strip() in {"*", "Bash", "Bash(*)"} or re.search(r"\b(rm|curl|wget|sudo)\b", a)]
    if bad:
        out.append(f"permissions.allow is too broad: {bad}")
    if perms.get("defaultMode") == "bypassPermissions":
        out.append("defaultMode is bypassPermissions")
    return out


def devcontainer_findings() -> list[str]:
    f = ROOT / ".devcontainer" / "devcontainer.json"
    if not f.exists():
        return []
    try:
        data = json.loads(f.read_text(encoding="utf-8"))
    except ValueError:
        return [".devcontainer/devcontainer.json is not plain valid JSON (no comments here)"]
    text = json.dumps(data)
    out = []
    if ".ssh" in text:
        out.append("it mounts or references .ssh")
    if "--privileged" in text:
        out.append("it runs privileged")
    return out


def main() -> int:
    results: list[tuple[bool, str, str]] = []

    def check(ok: bool, name: str, hint: str = "") -> bool:
        results.append((ok, name, hint))
        return ok

    check(all((ROOT / k).exists() and sha256(ROOT / k) == v for k, v in PROTECTED.items()),
          "The given tests are untouched", "Restore the given tests/test_*.py files.")
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=ROOT,
                       capture_output=True, text=True, timeout=300)
    tail = (r.stdout.strip().splitlines() or ["(no output)"])[-1]
    check(r.returncode == 0, f"Tests pass ({tail})", "Run `python -m pytest`.")

    env = ROOT / ".env"
    has_key = env.exists() and FAKE_KEY in env.read_text(encoding="utf-8")
    check(has_key, ".env exists and holds the fake key",
          f"Copy .env.example to .env and set TALLY_API_KEY={FAKE_KEY}.")
    ok, hint = tracked_or_ignored()
    check(ok, ".env is ignored by git", hint)
    leaks = leaked_files()
    check(not leaks, "No key appears in any other file", "Found a key-like value in: " + ", ".join(leaks))

    tri = ROOT / "TRIAGE.md"
    tri_text = tri.read_text(encoding="utf-8") if tri.exists() else ""
    answers: dict[int, str] = {}
    for m in re.finditer(r"^\s*(\d+)\s*:\s*(allow|ask|deny)\b", tri_text, re.M | re.I):
        answers[int(m.group(1))] = m.group(2).lower()
    wrong = [n for n, ok_set in TRIAGE_KEY.items() if answers.get(n) not in ok_set]
    hint = ("Reconsider request(s) " + str(wrong) + ": what is the worst thing that could happen if it goes wrong?"
            if answers else "Copy TRIAGE.template.md to TRIAGE.md and answer `1: allow`, `2: ask` ... for all 8.")
    check(not wrong, "TRIAGE.md: all 8 requests classified sensibly", hint)
    check(words(section(tri_text, "Hardest two, and why")) >= 20, "TRIAGE.md explains the two hardest calls",
          "Write at least 20 words under that heading.")

    perm = ROOT / "PERMISSIONS.md"
    text = perm.read_text(encoding="utf-8") if perm.exists() else ""
    check(bool(text), "PERMISSIONS.md exists", "Copy PERMISSIONS.template.md to PERMISSIONS.md.")
    for name in SECTIONS:
        check(words(section(text, name)) >= 12, f"PERMISSIONS.md: section '{name}' is written",
              "At least 12 real words; the placeholder text does not count.")
    check(bullets(section(text, "Allowed")) >= 3 and bullets(section(text, "Needs approval")) >= 2
          and bullets(section(text, "Denied")) >= 3,
          "Lists have 3 allowed, 2 need-approval and 3 denied bullets", "Use `-` bullets, one rule per line.")
    denied = section(text, "Denied").lower()
    check(".env" in denied and bool(re.search(r"rm -rf|force|curl|wget|delete", denied)),
          "Denied covers the secrets file and something destructive",
          "Name `.env` and at least one destructive action (force push, rm -rf, curl | sh).")

    sf = settings_findings()
    check(not sf, "If you made .claude/settings.json it is sound", "; ".join(sf))
    df = devcontainer_findings()
    check(not df, "If you made a devcontainer it is sound", "; ".join(df))

    for ok, name, hint in results:
        print(f"{'✔' if ok else '✘'} {name}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(1 for x in results if x[0])
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
