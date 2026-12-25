"""Build the review repository: `main` plus three agent pull-request branches.

Run from the lab folder:  python setup_branches.py
Creates ./review-repo/ (refuses if it already exists). Needs git on your PATH.
It only runs git commands inside review-repo/; it never touches anything else.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT / "review-repo"
BRANCHES = [  # (folder under prs/, branch name, commit message)
    ("pr1", "pr-1-per-person-totals", "Add per_person_totals"),
    ("pr2", "pr-2-settle-up", "Add settle_up"),
    ("pr3", "pr-3-version-flag", "Add --version flag"),
]


def git(*args: str) -> None:
    subprocess.run(["git", *args], cwd=REPO, check=True, capture_output=True, text=True)


def main() -> int:
    if REPO.exists():
        print("review-repo/ already exists. Delete that folder yourself (look inside it first) to start again.")
        return 1
    try:
        subprocess.run(["git", "--version"], check=True, capture_output=True)
    except (FileNotFoundError, subprocess.CalledProcessError):
        print("git was not found on your PATH.")
        return 1

    REPO.mkdir()
    for name in ("src", "tests"):
        shutil.copytree(ROOT / name, REPO / name, ignore=shutil.ignore_patterns("__pycache__", "*.egg-info"))
    for name in ("pyproject.toml", ".gitignore"):
        shutil.copy(ROOT / name, REPO / name)

    git("init", "-b", "main")
    # Local settings only: this repo has its own throwaway author, and no line-ending rewrites.
    git("config", "user.name", "Course Lab")
    git("config", "user.email", "lab@example.invalid")
    git("config", "core.autocrlf", "false")
    git("add", "-A")
    git("commit", "-m", "Tally baseline")

    for folder, branch, message in BRANCHES:
        git("switch", "-c", branch, "main")
        shutil.copytree(ROOT / "prs" / folder, REPO, dirs_exist_ok=True)
        git("add", "-A")
        git("commit", "-m", message)
    git("switch", "main")
    print("Created review-repo/ with branches: " + ", ".join(b for _, b, _ in BRANCHES))
    print("Next: cd review-repo, then `git diff main..pr-1-per-person-totals` and run the tests on each branch.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
