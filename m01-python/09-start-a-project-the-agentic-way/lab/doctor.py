"""doctor.py: a 20-point health check for a modern Python project. Standard library only.

Usage:   python doctor.py PATH_TO_PROJECT
It reads the project, runs its tests and the quality tools with the CURRENT Python
(so ruff, mypy and pytest must be installed in the environment you run it from),
and prints a scorecard. Exit code 0 = 20/20, 1 = anything less.
Nothing is changed in the project and nothing is sent anywhere.
"""
from __future__ import annotations

import ast
import re
import subprocess
import sys
import tomllib
from pathlib import Path
from typing import Callable

SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", "dist", "build"}
SECRET_RE = re.compile(r"sk-[A-Za-z0-9][A-Za-z0-9-]{8,}|AKIA[0-9A-Z]{16}")
Result = tuple[bool, str]


class Project:
    def __init__(self, root: Path) -> None:
        self.root = root
        raw = (root / "pyproject.toml").read_text(encoding="utf-8") if (root / "pyproject.toml").exists() else ""
        self.raw = raw
        try:
            self.toml = tomllib.loads(raw) if raw else {}
            self.toml_error = ""
        except tomllib.TOMLDecodeError as exc:
            self.toml = {}
            self.toml_error = str(exc)
        self.meta = self.toml.get("project", {})

    def files(self, pattern: str, under: str = "") -> list[Path]:
        base = self.root / under if under else self.root
        if not base.is_dir():
            return []
        return [p for p in base.rglob(pattern) if not (set(p.relative_to(self.root).parts) & SKIP_DIRS)]

    def run(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run([sys.executable, "-m", *args], cwd=self.root, capture_output=True, text=True, timeout=300)

    def packages(self) -> list[Path]:
        src = self.root / "src"
        return [p for p in src.iterdir() if (p / "__init__.py").exists()] if src.is_dir() else []

    def source_files(self) -> list[Path]:
        return self.files("*.py", "src")

    def test_files(self) -> list[Path]:
        return [p for p in self.files("*.py", "tests") if p.name.startswith("test_") or p.name.endswith("_test.py")]


def last_line(cp: subprocess.CompletedProcess[str]) -> str:
    lines = (cp.stdout + cp.stderr).strip().splitlines()
    return lines[-1][:120] if lines else "(no output)"


def c_pyproject(p: Project) -> Result:
    return (bool(p.raw) and not p.toml_error, p.toml_error or "pyproject.toml missing: it is the project's one config file")


def c_metadata(p: Project) -> Result:
    missing = [k for k in ("name", "version", "description") if not p.meta.get(k)]
    return (not missing, f"[project] is missing: {', '.join(missing)}")


def c_python(p: Project) -> Result:
    rp = str(p.meta.get("requires-python", ""))
    m = re.search(r">=\s*3\.(\d+)", rp)
    return (bool(m) and int(m.group(1)) >= 10, "requires-python should say which Python you support, e.g. \">=3.11\"")


def c_license(p: Project) -> Result:
    lic = p.meta.get("license")
    ok = isinstance(lic, str) and bool(lic) and (p.root / "LICENSE").exists()
    return (ok, 'use license = "MIT" (an SPDX string) and add a LICENSE file')


def c_no_email(p: Project) -> Result:
    emails = re.findall(r"[\w.+-]+@[\w-]+\.[\w.-]+", p.raw)
    return (bool(p.raw) and not emails, "pyproject.toml contains an email address; remove it unless you mean to publish it")


def c_src_layout(p: Project) -> Result:
    return (bool(p.packages()), "put the package in src/<name>/ with an __init__.py")


def c_entry_point(p: Project) -> Result:
    return (bool(p.meta.get("scripts")), "add [project.scripts] so the tool is a command")


def c_readme(p: Project) -> Result:
    path = p.root / "README.md"
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    return (len(re.findall(r"\w+", text)) >= 30 and "```" in text, "README.md needs 30+ words and at least one code block (how to install and run)")


def count_tests(path: Path) -> int:
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except SyntaxError:
        return 0
    return sum(isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test") for n in ast.walk(tree))


def c_tests_exist(p: Project) -> Result:
    n = sum(count_tests(f) for f in p.test_files())
    return (n >= 3, f"found {n} test functions in tests/; at least 3 expected")


def c_tests_pass(p: Project) -> Result:
    if not p.test_files():
        return (False, "no tests to run")
    cp = p.run("pytest", "-q", "-p", "no:cacheprovider")
    return (cp.returncode == 0, last_line(cp))


def c_annotated(p: Project) -> Result:
    bad: list[str] = []
    for f in p.source_files():
        try:
            tree = ast.parse(f.read_text(encoding="utf-8"))
        except SyntaxError:
            bad.append(f"{f.name}: syntax error")
            continue
        for n in ast.walk(tree):
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                args = n.args.posonlyargs + n.args.args + n.args.kwonlyargs
                if args and args[0].arg in ("self", "cls"):
                    args = args[1:]
                args += [a for a in (n.args.vararg, n.args.kwarg) if a]
                if any(a.annotation is None for a in args) or (n.returns is None and n.name != "__init__"):
                    bad.append(f"{f.name}:{n.name}")
    return (bool(p.source_files()) and not bad, f"not fully annotated: {', '.join(bad[:3]) or 'no source files'}")


def c_mypy(p: Project) -> Result:
    if "mypy" not in p.toml.get("tool", {}):
        return (False, "add a [tool.mypy] section (strict = true) to pyproject.toml")
    cp = p.run("mypy", "src")
    return (cp.returncode == 0, last_line(cp))


def c_ruff_check(p: Project) -> Result:
    if "select" not in p.toml.get("tool", {}).get("ruff", {}).get("lint", {}):
        return (False, 'add [tool.ruff.lint] select = ["E", "F", "I", "B", "UP"] to pyproject.toml')
    cp = p.run("ruff", "check", "src", "tests")
    return (cp.returncode == 0, last_line(cp))


def c_ruff_format(p: Project) -> Result:
    cp = p.run("ruff", "format", "--check", "src", "tests")
    return (cp.returncode == 0, last_line(cp))


def c_gitignore(p: Project) -> Result:
    path = p.root / ".gitignore"
    lines = {ln.strip().strip("/") for ln in path.read_text(encoding="utf-8").splitlines()} if path.exists() else set()
    return ({".venv", ".env", "__pycache__"} <= lines, ".gitignore must list .venv/, .env and __pycache__/")


def c_git(p: Project) -> Result:
    if not (p.root / ".git").exists():
        return (False, "run git init in the project folder and commit")
    env_git = ["git", "-C", str(p.root)]
    count = subprocess.run([*env_git, "rev-list", "--count", "HEAD"], capture_output=True, text=True)
    status = subprocess.run([*env_git, "status", "--porcelain"], capture_output=True, text=True)
    n = int(count.stdout.strip()) if count.returncode == 0 and count.stdout.strip().isdigit() else 0
    return (n >= 2 and status.stdout.strip() == "", f"{n} commit(s); uncommitted changes: {'yes' if status.stdout.strip() else 'no'}")


def c_no_setup_py(p: Project) -> Result:
    found = [n for n in ("setup.py", "setup.cfg") if (p.root / n).exists()]
    return (not found, f"legacy packaging file: {', '.join(found)}; pyproject.toml replaces it")


def c_no_legacy_code(p: Project) -> Result:
    hits: list[str] = []
    for f in p.files("*.py"):
        try:
            tree = ast.parse(f.read_text(encoding="utf-8"))
        except SyntaxError:
            continue
        for n in ast.walk(tree):
            if isinstance(n, ast.Import) and any(a.name == "unittest" for a in n.names):
                hits.append(f"{f.name}: unittest")
            if isinstance(n, ast.ImportFrom) and n.module in ("unittest",):
                hits.append(f"{f.name}: unittest")
            if isinstance(n, ast.Attribute) and n.attr == "path" and getattr(n.value, "id", "") == "os":
                hits.append(f"{f.name}: os.path")
            if isinstance(n, ast.ImportFrom) and n.module == "typing" and any(a.name in ("List", "Dict", "Optional", "Tuple", "Union") for a in n.names):
                hits.append(f"{f.name}: typing.List/Optional")
    return (not hits, f"legacy patterns: {', '.join(hits[:3])}")


def c_no_secrets(p: Project) -> Result:
    gi = (p.root / ".gitignore")
    ignored = {ln.strip().strip("/") for ln in gi.read_text(encoding="utf-8").splitlines()} if gi.exists() else set()
    problems: list[str] = []
    for f in p.root.rglob("*"):
        rel = f.relative_to(p.root)
        if not f.is_file() or set(rel.parts) & SKIP_DIRS:
            continue
        if f.name == ".env" and ".env" not in ignored:
            problems.append(".env is not ignored")
            continue
        if f.name == ".env" or f.stat().st_size > 1_000_000:
            continue
        try:
            if SECRET_RE.search(f.read_text(encoding="utf-8")):
                problems.append(f"key-like text in {rel.as_posix()}")
        except (UnicodeDecodeError, OSError):
            continue
    return (not problems, "; ".join(problems[:3]))


def c_agents(p: Project) -> Result:
    names = [n for n in ("AGENTS.md", "CLAUDE.md") if (p.root / n).exists()]
    text = (p.root / names[0]).read_text(encoding="utf-8") if names else ""
    return (len(re.findall(r"\w+", text)) >= 40 and "pytest" in text, "AGENTS.md: 40+ words, including how to run the tests (pytest)")


CHECKS: list[tuple[str, Callable[[Project], Result]]] = [
    ("pyproject.toml exists and parses", c_pyproject),
    ("[project] has name, version, description", c_metadata),
    ("requires-python says >=3.10 or newer", c_python),
    ("SPDX licence string and a LICENSE file", c_license),
    ("no email address in pyproject.toml", c_no_email),
    ("src layout: src/<package>/__init__.py", c_src_layout),
    ("a command-line entry point is declared", c_entry_point),
    ("README.md explains how to run it", c_readme),
    ("at least 3 tests in tests/", c_tests_exist),
    ("the tests pass", c_tests_pass),
    ("every function in src/ is fully type-annotated", c_annotated),
    ("mypy is configured and passes", c_mypy),
    ("ruff is configured and ruff check passes", c_ruff_check),
    ("ruff format --check passes", c_ruff_format),
    (".gitignore covers .venv, .env and __pycache__", c_gitignore),
    ("git repository with 2+ commits and a clean tree", c_git),
    ("no setup.py / setup.cfg", c_no_setup_py),
    ("no unittest, os.path or typing.List/Optional in the code", c_no_legacy_code),
    ("no secrets in the project folder", c_no_secrets),
    ("AGENTS.md tells an agent how to work here (and how to test)", c_agents),
]
CRITICAL = ("the tests pass", "no secrets in the project folder")


def diagnose(root: Path) -> list[tuple[str, bool, str]]:
    project = Project(root)
    out: list[tuple[str, bool, str]] = []
    for name, fn in CHECKS:
        try:
            ok, hint = fn(project)
        except Exception as exc:  # a broken project must not crash the doctor
            ok, hint = False, f"could not check: {type(exc).__name__}: {exc}"
        out.append((name, bool(ok), hint))
    return out


def main(argv: list[str]) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(argv) != 1 or not Path(argv[0]).is_dir():
        print("usage: python doctor.py PATH_TO_PROJECT", file=sys.stderr)
        return 2
    root = Path(argv[0]).resolve()
    results = diagnose(root)
    print(f"doctor: {root.name}\n")
    for name, ok, hint in results:
        print(("  ✔ " if ok else "  ✘ ") + name)
        if not ok and hint:
            print(f"      {hint}")
    score = sum(ok for _, ok, _ in results)
    print(f"\nscore: {score}/{len(results)}")
    return 0 if score == len(results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
