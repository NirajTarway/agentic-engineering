"""Check script for M01-09. Standard library only (pytest, ruff and mypy must be installed: they are used by doctor.py).

Run from the lab folder:  python check.py
It (1) makes sure doctor.py is the original measuring instrument and still tells a messy project from a good one,
(2) runs doctor.py on YOUR project in my_project/ and (3) reads your HEALTH.md.
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PLACEHOLDER = "(write here"
DOCTOR_SHA = "2f0ee7348315809060d52ebf8d0eab47dac14837df8b754e2d086ab6f555122e"
PASS_MARK = 18


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def section(text: str, heading: str) -> str | None:
    m = re.search(rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)", text, flags=re.MULTILINE | re.DOTALL)
    return None if not m else m.group(1)


def doctor(project: Path) -> tuple[int, list[str]]:
    """Run doctor.py on a project. Returns (score, names of the failed items)."""
    cp = subprocess.run([sys.executable, str(ROOT / "doctor.py"), str(project)], capture_output=True, text=True,
                        encoding="utf-8", timeout=600)
    m = re.search(r"score:\s*(\d+)/20", cp.stdout)
    failed = [ln[4:].strip() for ln in cp.stdout.splitlines() if ln.startswith("  ✘ ")]
    return (int(m.group(1)) if m else -1, failed)


def git(*args: str, cwd: Path) -> None:
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull)
    subprocess.run(["git", *args], cwd=cwd, env=env, capture_output=True, text=True, check=True)


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    results: list[tuple[bool, str, str]] = []

    def add(ok: bool, name: str, hint: str = "") -> None:
        results.append((bool(ok), name, hint))

    add(sha256(ROOT / "doctor.py") == DOCTOR_SHA, "doctor.py is the original (a measuring instrument you do not adjust to get a better score)",
        "restore doctor.py; to experiment, copy it to another name")

    messy, _ = doctor(ROOT / "samples" / "messy")
    add(0 <= messy <= 3, "doctor scores the messy sample 3/20 or lower", f"scored {messy}")

    with tempfile.TemporaryDirectory() as tmp:
        good = Path(tmp) / "good"
        shutil.copytree(ROOT / "samples" / "good", good)
        git("init", "-q", "-b", "main", cwd=good)
        git("config", "user.name", "Lab", cwd=good)
        git("config", "user.email", "lab@example.invalid", cwd=good)
        git("config", "core.autocrlf", "false", cwd=good)
        git("add", "-A", cwd=good)
        git("commit", "-q", "-m", "Add goodtool package", cwd=good)
        (good / "README.md").write_text((good / "README.md").read_text(encoding="utf-8") + "\nSee AGENTS.md for agents.\n", encoding="utf-8")
        git("commit", "-q", "-a", "-m", "Mention AGENTS.md in the README", cwd=good)
        good_score, good_failed = doctor(good)
    add(good_score == 20, "doctor scores the good sample 20/20 (once it is in git)", f"scored {good_score}; failed: {good_failed}")

    mine = ROOT / "my_project"
    exists = (mine / "pyproject.toml").exists()
    add(exists, "my_project/ exists with a pyproject.toml", "scaffold your project in lab/my_project (lab README, step 3)")
    score, failed = doctor(mine) if exists else (-1, [])
    add(score >= PASS_MARK, f"doctor scores my_project at least {PASS_MARK}/20", f"scored {score}; still failing: {failed}")
    add(exists and not any(n.startswith(("the tests pass", "no secrets")) for n in failed) and score >= 0,
        "...and the two critical items pass: the tests pass, and no secrets", f"failing: {failed}")

    own = False
    if exists:
        py = [p for p in (mine / "src").rglob("*.py")] if (mine / "src").is_dir() else []
        lines = sum(1 for p in py for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip())
        mentions_sample = any("goodtool" in p.read_text(encoding="utf-8", errors="ignore") for p in py + [mine / "pyproject.toml"])
        own = lines >= 15 and not mentions_sample
    add(own, "my_project is your own project, not a copy of the sample (15+ lines of code in src/, no 'goodtool')",
        "pick your own small tool and name")

    health = (ROOT / "HEALTH.md").read_text(encoding="utf-8") if (ROOT / "HEALTH.md").exists() else ""
    fixed = section(health, "What I fixed or decided") or ""
    limits = section(health, "What the doctor cannot tell me") or ""
    add(PLACEHOLDER not in health and re.search(r"\b\d{1,2}/20\b", fixed) is not None and len(re.findall(r"\w+", fixed)) >= 40
        and len(re.findall(r"\w+", limits)) >= 20,
        "HEALTH.md: your score (like 19/20), what you fixed or decided (40+ words), what the doctor cannot tell you (20+ words)",
        "copy HEALTH.template.md to HEALTH.md")

    passed = sum(1 for ok, _, _ in results if ok)
    print("M01-09 check\n")
    for ok, name, hint in results:
        print(("  ✔ " if ok else "  ✘ ") + name)
        if not ok and hint:
            print(f"      hint: {hint}")
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
