"""Run the `run:` commands of your GitHub Actions workflow on this computer.

    python ci_local.py [folder]

This is a rehearsal, not GitHub: it does not run `uses:` actions or the install step, and your
machine differs from GitHub's. But if a command fails here, it will fail there. Standard library only.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def workflow_file(root: Path) -> Path | None:
    files = sorted((root / ".github" / "workflows").glob("*.y*ml"))
    return files[0] if files else None


def workflow_commands(text: str) -> list[str]:
    """Every shell command in `run:` steps (single-line and `|` block forms)."""
    lines = text.splitlines()
    cmds: list[str] = []
    i = 0
    while i < len(lines):
        m = re.match(r"^(\s*)(?:-\s+)?run:\s*(.*)$", lines[i])
        i += 1
        if not m:
            continue
        indent, value = len(m.group(1)), m.group(2).strip()
        if value in ("|", "|-", ">", ">-"):
            while i < len(lines) and (not lines[i].strip() or len(lines[i]) - len(lines[i].lstrip()) > indent):
                if lines[i].strip():
                    cmds.append(lines[i].strip())
                i += 1
        elif value:
            cmds.append(value.strip("'\""))
    return cmds


def is_install(cmd: str) -> bool:
    return bool(re.match(r"(python\d*(\.\d+)? -m )?pip install", cmd))


def run_workflow(root: Path) -> list[tuple[str, int]]:
    """Run each non-install command in `root`; returns (command, exit code) pairs."""
    wf = workflow_file(root)
    if wf is None:
        return []
    env = dict(os.environ)
    env["PATH"] = str(Path(sys.executable).parent) + os.pathsep + env.get("PATH", "")
    env["PYTHONPATH"] = str(root / "src")
    out = []
    for cmd in workflow_commands(wf.read_text(encoding="utf-8")):
        if is_install(cmd):
            continue
        r = subprocess.run(cmd, shell=True, cwd=root, env=env, capture_output=True, text=True, timeout=300)
        out.append((cmd, r.returncode))
    return out


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent
    results = run_workflow(root)
    if not results:
        print("No workflow found (or no run: steps) under .github/workflows/")
        return 1
    for cmd, rc in results:
        print(f"{'✔' if rc == 0 else '✘'} {cmd}")
    bad = [c for c, rc in results if rc != 0]
    print("CI would FAIL" if bad else "CI would pass")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
