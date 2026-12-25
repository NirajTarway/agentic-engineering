"""Build the messy practice repository for M01-07. Standard library only (git must be installed).

Run once from the lab folder:  python setup_repo.py
It creates  playground/work/  (a local repository with a messy, UNPUSHED history)
and         playground/remote.git/  (an empty bare repository that plays the part of GitHub).
It never touches anything outside the playground folder, and it uses a throwaway identity.
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PLAYGROUND = ROOT / "playground"
WORK = PLAYGROUND / "work"
REMOTE = PLAYGROUND / "remote.git"
IDENTITY_NAME = "Lab Learner"
IDENTITY_EMAIL = "learner@example.invalid"
FAKE_SECRET = "sk-FAKE-for-lab-only"

README = "# notes\n\nA tiny notes helper used to practise Git.\n"
PYPROJECT = """[project]
name = "notes"
version = "0.1.0"
requires-python = ">=3.11"

[build-system]
requires = ["setuptools>=77"]
build-backend = "setuptools.build_meta"

[tool.setuptools.packages.find]
where = ["src"]
"""
INIT = '"""A tiny notes helper."""\n'
CORE_V1 = '''"""Core note functions."""


def add_note(notes: list[str], text: str) -> list[str]:
    """Return a new list with the note added; blank notes are ignored."""
    if not text.strip():
        return list(notes)
    return [*notes, text.strip()]
'''
CORE_V2 = CORE_V1 + '''

def count(notes: list[str]) -> int:
    """How many notes there are."""
    return len(notes)
'''
TESTS = '''from notes.core import add_note, count


def test_add_note_ignores_blank() -> None:
    assert add_note(["a"], "   ") == ["a"]


def test_add_and_count() -> None:
    assert count(add_note(["a"], " b ")) == 2
'''
ENV = f"API_KEY={FAKE_SECRET}\n"

# The files that must exist (with exactly this content) in the learner's final commit.
FILES = {
    "README.md": README,
    "pyproject.toml": PYPROJECT,
    "src/notes/__init__.py": INIT,
    "src/notes/core.py": CORE_V2,
    "tests/test_core.py": TESTS,
}
# Files that must NOT be tracked in the final commit.
JUNK = [".env", "src/notes/__pycache__/core.cpython-312.pyc", "data/export.csv"]


def git(*args: str, cwd: Path = WORK) -> str:
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull)
    done = subprocess.run(["git", *args], cwd=cwd, env=env, capture_output=True, text=True, check=True)
    return done.stdout


def write(rel: str, text: str | bytes) -> None:
    path = WORK / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(text, bytes):
        path.write_bytes(text)
    else:
        path.write_text(text, encoding="utf-8", newline="\n")


def commit(message: str) -> None:
    git("add", "-A")
    git("commit", "-q", "-m", message)


def main() -> int:
    if PLAYGROUND.exists():
        print(f"{PLAYGROUND} already exists, so nothing was changed.")
        print("To start over, delete that folder yourself (check what is in it first), then run this again.")
        return 1
    WORK.mkdir(parents=True)
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(REMOTE)], check=True)
    git("init", "-q", "-b", "main")
    git("config", "user.name", IDENTITY_NAME)
    git("config", "user.email", IDENTITY_EMAIL)
    git("config", "core.autocrlf", "false")
    git("remote", "add", "origin", str(REMOTE))

    write("README.md", README)
    commit("Initial commit")

    write("pyproject.toml", PYPROJECT)
    write("src/notes/__init__.py", INIT)
    write("src/notes/core.py", CORE_V1)
    write(".env", ENV)
    commit("wip")

    write("tests/test_core.py", TESTS)
    write("src/notes/__pycache__/core.cpython-312.pyc", b"\x00junk-bytecode\x00" * 8)
    write("data/export.csv", "".join(f"{i},note number {i},2026-01-01\n" for i in range(40000)))
    commit("fix")

    write("src/notes/core.py", CORE_V2)
    commit("asdf")

    write("README.md", README + "\nRun the tests with `python -m pytest`.\n")
    commit("update")
    write("README.md", README)  # the final README is the short one: keeps FILES exact
    commit("stuff")

    print(f"Created {WORK}")
    print(f"and an empty 'remote' at {REMOTE}")
    print("Nothing has been pushed. Now open the lab README, step 2.")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
