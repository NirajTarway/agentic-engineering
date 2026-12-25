"""Pre-course readiness check for learners. Standard library only.

Run:  python readiness.py
It checks the things that most often block people on day one: the Python version, git,
creating a virtual environment, and whether pip can reach the package index.
It installs nothing and sends nothing about you anywhere (the pip check is a dry run of a public package).
Exit code 0 = everything required is fine. 1 = fix the lines marked FAIL.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def run(cmd: list[str], timeout: int = 90) -> tuple[int, str]:
    try:
        done = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return done.returncode, (done.stdout + done.stderr).strip()
    except (OSError, subprocess.TimeoutExpired) as exc:
        return 1, str(exc)


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    required_failed = 0
    print("Agentic Engineering: readiness check\n")

    ok = sys.version_info >= (3, 11)
    print(f"{'ok  ' if ok else 'FAIL'} Python {sys.version.split()[0]} (3.11 or newer is needed)")
    required_failed += not ok

    code, out = run(["git", "--version"]) if shutil.which("git") else (1, "git not found on PATH")
    print(f"{'ok  ' if code == 0 else 'FAIL'} {out.splitlines()[0] if out else 'git'}")
    required_failed += code != 0

    with tempfile.TemporaryDirectory() as tmp:
        code, out = run([sys.executable, "-m", "venv", str(Path(tmp) / "v")])
    print(f"{'ok  ' if code == 0 else 'FAIL'} can create a virtual environment" + ("" if code == 0 else f" ({out.splitlines()[-1] if out else ''})"))
    required_failed += code != 0

    code, out = run([sys.executable, "-m", "pip", "--version"])
    print(f"{'ok  ' if code == 0 else 'FAIL'} pip is available" + ("" if code == 0 else " (try: python -m ensurepip)"))
    required_failed += code != 0

    code, out = run([sys.executable, "-m", "pip", "install", "--dry-run", "--quiet", "--disable-pip-version-check", "pytest"], timeout=120)
    print(f"{'ok  ' if code == 0 else 'WARN'} pip can reach the package index (dry run, installs nothing)"
          + ("" if code == 0 else " (offline, or a proxy? Several labs need the network once)"))

    print(f"{'ok  ' if shutil.which('uv') else 'info'} uv " + ("found" if shutil.which("uv") else "not found (optional: the course also works with venv and pip)"))
    print("info You also need: a terminal, a text editor, and one agentic editor or command-line agent (M03-01 helps you choose).")
    print("info GitHub account: useful for the CI lessons (M06-05 has a no-account route, `ci_local.py`; M09-02 and the capstone also write a workflow).")
    print("\n" + ("Ready." if required_failed == 0 else f"{required_failed} required item(s) need fixing before day one."))
    return 0 if required_failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
