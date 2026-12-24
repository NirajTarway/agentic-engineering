"""Build the reference solution as a real git repository: python build_history.py [dest]

It copies the starter into a new folder (default reference_solution/work/ref), commits it as the baseline, then adds
the files from final/ in the order a disciplined engineer would: spec, tasks and instructions, tests before code for each
task, review, report. Run `python check.py` inside the result. Standard library only; needs git.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STARTER = HERE.parent / "starter"
FINAL = HERE / "final"

# (commit message, [paths relative to final/]), in order
STEPS = [
    ("T1: spec and acceptance criteria for CSV import", ["SPEC.md"]),
    ("T1: task list and agent instructions", ["TASKS.md", "AGENTS.md"]),
    ("T2: failing tests for CSV parsing and validation (AC1-AC5, AC8)", ["tests/test_import.py"]),
    ("T2: implement the importer", ["src/tally/importer.py"]),
    ("T3: failing tests for the import command (AC1, AC3, AC4, AC6, AC7)", ["tests/test_import_cli.py"]),
    ("T3: add the import command with --dry-run", ["src/tally/cli.py"]),
    ("T4: review notes and pull request description", ["REVIEW.md", "PULL_REQUEST.md"]),
    ("T5: engineering report", ["REPORT.md"]),
]


def git(repo: Path, *args: str) -> None:
    env = dict(os.environ, GIT_AUTHOR_NAME="Course Example", GIT_AUTHOR_EMAIL="example@example.com",
               GIT_COMMITTER_NAME="Course Example", GIT_COMMITTER_EMAIL="example@example.com")
    subprocess.run(["git", *args], cwd=repo, env=env, check=True, capture_output=True, text=True)


def main() -> None:
    dest = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "work" / "ref"
    if dest.exists():
        raise SystemExit(f"{dest} already exists; remove it by its exact path first")
    shutil.copytree(STARTER, dest, ignore=shutil.ignore_patterns(".venv", "__pycache__", ".pytest_cache", "*.egg-info", ".git"))
    git(dest, "init", "-q", "-b", "main")
    git(dest, "config", "core.autocrlf", "false")
    git(dest, "add", "-A")
    git(dest, "commit", "-q", "-m", "Baseline: Tally at the course snapshot")
    for message, paths in STEPS:
        for rel in paths:
            target = dest / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(FINAL / rel, target)
        git(dest, "add", "-A")
        git(dest, "commit", "-q", "-m", message)
    print(f"Built {dest} with {len(STEPS) + 1} commits. Now: cd there, pip install -r requirements.txt, python check.py")


if __name__ == "__main__":
    main()
