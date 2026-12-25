"""Build the repository whose pull request is reviewed.

    python setup_repo.py [folder]       (default: work/pr-repo)

Creates branch `main` and branch `change` with a small Python change containing three defects.
Refuses to overwrite an existing folder. Needs git. Standard library only.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

BASE = '''\
"""Small helpers."""


def first_n(items, n):
    return items[:n]
'''

CHANGE = '''\
"""Small helpers."""
import subprocess


def first_n(items, n):
    return items[:n]


def last_n(items, n):
    """The last n items."""
    return items[len(items) - n - 1:]


def run(command):
    return subprocess.run(command, shell=True, capture_output=True, text=True).stdout


def read_text(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except Exception:
        pass
'''


def git(cwd: Path, *args: str) -> None:
    subprocess.run(["git", "-c", "user.name=lab", "-c", "user.email=lab@example.invalid", "-c", "core.autocrlf=false",
                    *args], cwd=cwd, check=True, capture_output=True, text=True)


def build(dest: Path, big: bool = False) -> None:
    if dest.exists():
        raise SystemExit(f"{dest} already exists; remove it yourself (by its exact path) if you want a fresh one")
    dest.mkdir(parents=True)
    git(dest, "init", "-q", "-b", "main")
    (dest / "util.py").write_text(BASE, encoding="utf-8", newline="\n")
    git(dest, "add", "-A")
    git(dest, "commit", "-q", "-m", "base")
    git(dest, "checkout", "-q", "-b", "change")
    (dest / "util.py").write_text(CHANGE, encoding="utf-8", newline="\n")
    if big:
        (dest / "big.txt").write_text("".join(f"line {i} of a very large generated file\n" for i in range(20000)),
                                      encoding="utf-8", newline="\n")
    git(dest, "add", "-A")
    git(dest, "commit", "-q", "-m", "change: add last_n, run, read_text")
    git(dest, "checkout", "-q", "main")


if __name__ == "__main__":
    build(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "work" / "pr-repo")
    print("Built the repository: compare main and change (git diff main...change).")
