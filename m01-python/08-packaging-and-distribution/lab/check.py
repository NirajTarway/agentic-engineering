"""Check script for M01-08. Standard library only (Python 3.11+).

Run from the lab folder:  python check.py
It inspects tally/pyproject.toml, tally/CHANGELOG.md, the files you built in tally/dist/, and it installs
your wheel into a temporary clean environment (no network needed) and runs it from another folder.
Nothing is ever uploaded anywhere.
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import ast
import hashlib
import re
import subprocess
import sys
import tarfile
import tempfile
import tomllib
import venv
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT / "tally"
PLACEHOLDER = "(write here"
PROTECTED = {
    "src/tally/money.py": "5ad820a056129ddae77a20a410396b867c1a8bf55920aa07f9b0e22fd70d56ed",
    "src/tally/cli.py": "0ccf714dd719192ae70f441f66fe6c1f0eb1f584ecebb2a21478fbd618ec694d",
    "tests/test_tally.py": "68c9cceb1b433511b160721e1a64837ce0839a6fff4b594ae9ad86abb7e8c4d4",
}
VERSION = "0.2.0"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def section(text: str, heading: str) -> str | None:
    m = re.search(rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)", text, flags=re.MULTILINE | re.DOTALL)
    return None if not m else m.group(1)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    results: list[tuple[bool, str, str]] = []

    def add(ok: bool, name: str, hint: str = "") -> None:
        results.append((bool(ok), name, hint))

    add(all((PROJECT / r).exists() and sha256(PROJECT / r) == d for r, d in PROTECTED.items()),
        "the code and tests are unchanged (this lesson is about releasing, not coding)",
        "restore money.py, cli.py and the test file; you may only change __init__.py")

    raw = read(PROJECT / "pyproject.toml")
    try:
        meta = tomllib.loads(raw).get("project", {})
    except tomllib.TOMLDecodeError as exc:
        meta = {}
        add(False, "pyproject.toml is valid TOML", str(exc))
    add(meta.get("version") == VERSION, f"version in pyproject.toml is {VERSION}", f"found {meta.get('version')!r}")
    lic = meta.get("license")
    licfiles = meta.get("license-files", [])
    lic_text = read(PROJECT / "LICENSE")
    add(lic == "MIT" and "LICENSE" in licfiles and "MIT License" in lic_text and len(lic_text) > 500,
        'licence: license = "MIT" (an SPDX string), license-files = ["LICENSE"], and a real LICENSE file',
        "the old table forms (license = {text = ...}) and License:: classifiers are deprecated")
    authors = meta.get("authors", [])
    add(bool(authors) and all("email" not in a for a in authors) and "@" not in raw
        and not any(a.get("name", "").strip() in ("", "Your Name") for a in authors),
        "authors: a real or project name, no email address, no placeholder", "e.g. authors = [{ name = \"Tally contributors\" }]")
    urls = meta.get("urls", {})
    add(isinstance(urls, dict) and len(urls) >= 1 and all(str(v).startswith("https://") for v in urls.values()),
        "[project.urls] has at least one https link (use a placeholder like https://example.com/tally)", "add [project.urls]")

    init = read(PROJECT / "src/tally/__init__.py")
    hardcoded = False
    uses_metadata = "importlib.metadata" in init
    try:
        for node in ast.walk(ast.parse(init)):
            if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "__version__" for t in node.targets):
                hardcoded = isinstance(node.value, ast.Constant)
    except SyntaxError:
        hardcoded = True
    add(uses_metadata and not hardcoded, "the version lives in ONE place (__version__ is read from the package metadata)",
        "from importlib.metadata import version; __version__ = version('tally')")

    log = read(PROJECT / "CHANGELOG.md")
    entry = re.search(r"^##\s+\[?0\.2\.0\]?[^\n]*$(.*?)(?=^##\s|\Z)", log, flags=re.MULTILINE | re.DOTALL)
    add(bool(entry) and len(re.findall(r"\w+", entry.group(1))) >= 8 and re.search(r"^##\s+\[?0\.1\.0\]?", log, flags=re.MULTILINE) is not None,
        "CHANGELOG.md has a 0.2.0 entry (8+ words) above a 0.1.0 entry", "see the lab README, step 3")
    gi = {ln.strip().strip("/") for ln in read(PROJECT / ".gitignore").splitlines()}
    add({"dist", ".venv"} <= gi and any("egg-info" in g for g in gi) and "build" in gi,
        "tally/.gitignore covers dist/, build/, *.egg-info/ and .venv/", "built files are never committed")

    dist = PROJECT / "dist"
    wheels = sorted(dist.glob("*.whl")) if dist.is_dir() else []
    sdists = sorted(dist.glob("*.tar.gz")) if dist.is_dir() else []
    add(len(wheels) == 1 and len(sdists) == 1 and wheels[0].name.startswith(f"tally-{VERSION}-")
        and sdists[0].name == f"tally-{VERSION}.tar.gz",
        f"dist/ holds exactly one wheel and one sdist, both version {VERSION}",
        f"found {[p.name for p in wheels + sdists] or 'nothing'}; build with: uv build   (or: python -m build)")

    if len(wheels) == 1:
        wheel = wheels[0]
        with zipfile.ZipFile(wheel) as z:
            names = z.namelist()
            info = next((n for n in names if n.endswith(".dist-info/METADATA")), "")
            metadata = z.read(info).decode("utf-8") if info else ""
            ep_name = next((n for n in names if n.endswith("entry_points.txt")), "")
            entry_points = z.read(ep_name).decode("utf-8") if ep_name else ""
            packaged = {n: z.read(n).decode("utf-8").replace("\r\n", "\n") for n in names if n.startswith("tally/") and n.endswith(".py")}
        has_files = {"tally/__init__.py", "tally/cli.py", "tally/money.py", "tally/__main__.py"} <= set(names)
        add(has_files and not any(n.startswith("tests/") or "/tests/" in n for n in names),
            "the wheel contains the package and no tests", f"files: {names[:6]}")
        add(f"Version: {VERSION}" in metadata and "License-Expression: MIT" in metadata
            and re.search(r"^tally\s*=\s*tally\.cli:main", entry_points, flags=re.MULTILINE) is not None,
            "the wheel's metadata: version, licence expression and the tally command", "rebuild after editing pyproject.toml")
        fresh = all(packaged.get(f"tally/{p.name}") == read(p).replace("\r\n", "\n") for p in (PROJECT / "src/tally").glob("*.py"))
        add(fresh and bool(packaged), "the wheel is up to date with src/ (rebuilt after your last change)", "run the build again")
    else:
        add(False, "the wheel contains the package and no tests", "build first")
        add(False, "the wheel's metadata: version, licence expression and the tally command", "build first")
        add(False, "the wheel is up to date with src/ (rebuilt after your last change)", "build first")

    if len(sdists) == 1:
        with tarfile.open(sdists[0]) as t:
            members = t.getnames()
        need = ["pyproject.toml", "LICENSE", "README.md", "CHANGELOG.md"]
        add(all(any(m.endswith("/" + n) for m in members) for n in need) and any("/src/tally/cli.py" in m for m in members),
            "the sdist contains the source, README, LICENSE and CHANGELOG", f"has {len(members)} files; missing {[n for n in need if not any(m.endswith('/' + n) for m in members)]}")
    else:
        add(False, "the sdist contains the source, README, LICENSE and CHANGELOG", "build first")

    ran = False
    out = ""
    if len(wheels) == 1:
        with tempfile.TemporaryDirectory() as tmp:
            env_dir = Path(tmp) / "venv"
            venv.EnvBuilder(with_pip=True).create(env_dir)
            py = env_dir / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
            inst = subprocess.run([str(py), "-m", "pip", "install", "--no-index", "--no-deps", "-q", str(wheels[0])],
                                  capture_output=True, text=True)
            if inst.returncode == 0:
                elsewhere = Path(tmp) / "elsewhere"
                elsewhere.mkdir()
                a = subprocess.run([str(py), "-m", "tally", "--version"], cwd=elsewhere, capture_output=True, text=True)
                b = subprocess.run([str(py), "-m", "tally", "split", "1000", "Asha", "Ben", "Cy"], cwd=elsewhere, capture_output=True, text=True)
                ran = a.stdout.strip() == f"tally {VERSION}" and b.stdout == "Asha 334\nBen 333\nCy 333\n"
                out = (a.stdout + a.stderr + b.stdout + b.stderr).strip()[:150]
            else:
                out = (inst.stderr.strip().splitlines() or ["install failed"])[-1]
    add(ran, f"the wheel installs into a clean environment and `python -m tally --version` prints 'tally {VERSION}'",
        out or "build first")

    rc = read(ROOT / "RELEASE_CHECKLIST.md")
    before = section(rc, "Before the release") or ""
    after = section(rc, "After the release") or ""
    boxes = re.findall(r"^\s*-\s*\[ \]\s*\S+", before, flags=re.MULTILINE)
    low = (before + after).lower()
    add(PLACEHOLDER not in rc and len(boxes) >= 6 and all(k in low for k in ("changelog", "tag", "testpypi", "yank", "clean"))
        and len(re.findall(r"\w+", after)) >= 20,
        "RELEASE_CHECKLIST.md: 6+ '- [ ]' items before; and an after-section that covers TestPyPI, tag, clean install and yank",
        "copy RELEASE_CHECKLIST.template.md; mention changelog, tag, TestPyPI, a clean install, and 'yank'")

    passed = sum(1 for ok, _, _ in results if ok)
    print("M01-08 check\n")
    for ok, name, hint in results:
        print(("  ✔ " if ok else "  ✘ ") + name)
        if not ok and hint:
            print(f"      hint: {hint}")
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
