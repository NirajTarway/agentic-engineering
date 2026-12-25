"""Check script for M01-03. Standard library only (needs network once: it builds a temporary venv and installs your project).

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT / "project"
PLACEHOLDER = "(write here)"
PROTECTED = {
    "flat/money.py": "5ad820a056129ddae77a20a410396b867c1a8bf55920aa07f9b0e22fd70d56ed",
    "flat/tally.py": "cb77ca1b46cbb5ae829a2a1335246afba01255453f9083da4880666750f9a62f",
    "flat/test_tally.py": "b5a3055207765c522250f0c29c216cbb0245f7b8ed275005ffcd24222eee37cb",
    "flat/setup.py": "d259322288003c414fb09ef8065239abf00096f08608a0877cbbb4919317b6c9",
}
EXPECTED_OUT = "Asha 334\nBen 333\nCy 333\n"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, heading: str) -> str | None:
    m = re.search(rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)", text, flags=re.MULTILINE | re.DOTALL)
    return None if not m else m.group(1)


def run(cmd: list[str], cwd: Path, timeout: int = 300) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)


def main() -> int:
    results: list[tuple[bool, str, str]] = []

    def add(ok: bool, name: str, hint: str = "") -> None:
        results.append((bool(ok), name, hint))

    add(all((ROOT / r).exists() and sha256(ROOT / r) == d for r, d in PROTECTED.items()),
        "the flat/ project is unchanged (you build a copy in project/)", "restore flat/ from the original lab")

    if not PROJECT.is_dir():
        add(False, "project/ exists", "create project/ next to flat/ and build the modern layout there")
        for name in ("layout: pyproject.toml, src/tally/__init__.py, src/tally/__main__.py, tests/",
                     "no legacy files (setup.py, setup.cfg, MANIFEST.in) and no scripts left at the top level",
                     "no sys.path hacks anywhere", "pyproject.toml: metadata is complete",
                     "pyproject.toml: a `tally` command is declared under [project.scripts]",
                     "pyproject.toml contains no email address",
                     "without installing, `import tally` fails (the src layout is doing its job)",
                     "pip install -e works in a fresh virtual environment",
                     "the `tally` command prints the right split from another folder",
                     "python -m tally prints the same", "your tests pass (3 or more tests)",
                     ".gitignore covers .venv, __pycache__ and build output"):
            add(False, name, "needs project/ first")
    else:
        add(True, "project/ exists")
        has_layout = all((PROJECT / p).exists() for p in ("pyproject.toml", "src/tally/__init__.py", "src/tally/__main__.py")) \
            and any((PROJECT / "tests").glob("test_*.py"))
        add(has_layout, "layout: pyproject.toml, src/tally/__init__.py, src/tally/__main__.py, tests/",
            "the package lives in src/tally/, the tests in tests/")
        legacy = [n for n in ("setup.py", "setup.cfg", "MANIFEST.in", "tally.py", "money.py") if (PROJECT / n).exists()]
        add(not legacy, "no legacy files (setup.py, setup.cfg, MANIFEST.in) and no scripts left at the top level",
            "remove: " + ", ".join(legacy))
        hacks = [str(p.relative_to(PROJECT)) for p in list(PROJECT.glob("src/**/*.py")) + list(PROJECT.glob("tests/**/*.py"))
                 if "sys.path" in p.read_text(encoding="utf-8")]
        add(not hacks, "no sys.path hacks anywhere", "found in: " + ", ".join(hacks))

        text = (PROJECT / "pyproject.toml").read_text(encoding="utf-8") if (PROJECT / "pyproject.toml").exists() else ""
        try:
            meta = tomllib.loads(text)
        except Exception as exc:
            meta = {}
            print("pyproject.toml does not parse:", exc)
        proj = meta.get("project", {})
        build = meta.get("build-system", {})
        complete = proj.get("name") == "tally" and bool(proj.get("version")) and words(proj.get("description", "")) >= 3 \
            and "3.11" in proj.get("requires-python", "") and bool(build.get("requires")) and bool(build.get("build-backend")) \
            and (PROJECT / proj.get("readme", "README.md")).exists() if proj else False
        add(complete, "pyproject.toml: metadata is complete",
            "needs name = tally, a version, a description (3+ words), requires-python >=3.11, [build-system], and a README that exists")
        add("tally" in proj.get("scripts", {}), "pyproject.toml: a `tally` command is declared under [project.scripts]",
            'add [project.scripts] with tally = "tally.cli:main"')
        add(re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text) is None, "pyproject.toml contains no email address",
            "tools such as `uv init` copy your git email into authors: review generated files and remove personal details")

        bare = run([sys.executable, "-c", "import sys; sys.path[:] = [p for p in sys.path if 'site-packages' not in p]; import tally"], PROJECT, 60)
        add(bare.returncode != 0, "without installing, `import tally` fails (the src layout is doing its job)",
            "a tally.py or tally/ folder sits at the top of project/: move it under src/")

        tmp = Path(tempfile.mkdtemp(prefix="m0103_"))
        try:
            venv = tmp / "venv"
            run([sys.executable, "-m", "venv", str(venv)], tmp, 120)
            vpy = venv / ("Scripts/python.exe" if (venv / "Scripts").exists() else "bin/python")
            inst = run([str(vpy), "-m", "pip", "install", "-q", "-e", str(PROJECT), "pytest"], tmp)
            add(inst.returncode == 0, "pip install -e works in a fresh virtual environment",
                (inst.stderr.strip().splitlines() or ["(no message)"])[-1][:120] + "  (needs network access for the build tool)")
            other = tmp / "elsewhere"
            other.mkdir()
            exe = venv / ("Scripts/tally.exe" if (venv / "Scripts").exists() else "bin/tally")
            if inst.returncode == 0 and exe.exists():
                out = run([str(exe), "split", "1000", "Asha", "Ben", "Cy"], other, 60)
                add(out.stdout.replace("\r\n", "\n") == EXPECTED_OUT, "the `tally` command prints the right split from another folder",
                    f"got: {out.stdout!r} {out.stderr.strip()[-80:]}")
            else:
                add(False, "the `tally` command prints the right split from another folder", "install first, and declare [project.scripts]")
            if inst.returncode == 0:
                out = run([str(vpy), "-m", "tally", "split", "1000", "Asha", "Ben", "Cy"], other, 60)
                add(out.stdout.replace("\r\n", "\n") == EXPECTED_OUT, "python -m tally prints the same",
                    f"got: {out.stdout!r} {out.stderr.strip()[-80:]}")
                pt = run([str(vpy), "-m", "pytest", "-q", "-p", "no:cacheprovider"], PROJECT)
                last = (pt.stdout.strip().splitlines() or ["(no output)"])[-1]
                m = re.search(r"(\d+) passed", last)
                add(pt.returncode == 0 and m is not None and int(m.group(1)) >= 3, "your tests pass (3 or more tests)", last)
            else:
                add(False, "python -m tally prints the same", "install first")
                add(False, "your tests pass (3 or more tests)", "install first")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

        gi = (PROJECT / ".gitignore").read_text(encoding="utf-8") if (PROJECT / ".gitignore").exists() else ""
        add(".venv" in gi and "__pycache__" in gi and ("egg-info" in gi or "dist" in gi),
            ".gitignore covers .venv, __pycache__ and build output", "add .venv/, __pycache__/, *.egg-info/ and dist/")

    notes = ROOT / "LAYOUT_NOTES.md"
    if not notes.exists():
        add(False, "LAYOUT_NOTES.md exists", "copy LAYOUT_NOTES.template.md to LAYOUT_NOTES.md")
        add(False, "LAYOUT_NOTES.md: why the src layout (20+ words, with reasons)", "")
        add(False, "LAYOUT_NOTES.md: what pyproject.toml replaced", "")
    else:
        t = notes.read_text(encoding="utf-8")
        add(True, "LAYOUT_NOTES.md exists")
        why = section(t, "Why the src layout") or ""
        hits = [k for k in ("install", "accident", "working directory", "shadow", "test", "import") if k in why.lower()]
        add(words(why) >= 20 and len(hits) >= 2, "LAYOUT_NOTES.md: why the src layout (20+ words, with reasons)",
            "explain what bug the src layout prevents (importing the working copy by accident instead of the installed package)")
        rep = section(t, "What pyproject.toml replaced") or ""
        add(words(rep) >= 10 and "setup.py" in rep, "LAYOUT_NOTES.md: what pyproject.toml replaced (mentions setup.py)",
            "say what setup.py (and friends) did, and what now does it")

    print("\nM01-03 check\n" + "-" * 40)
    for ok, name, hint in results:
        print(("✔ " if ok else "✘ ") + name)
        if not ok and hint:
            print("    hint:", hint)
    passed = sum(ok for ok, _, _ in results)
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
