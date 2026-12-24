"""Check script for M06-04. Standard library only (git and pytest must be installed).

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import io
import re
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import setup_repo  # noqa: E402

REPO = ROOT / "work" / "tally-prod"
PLACEHOLDER = "(write here)"
BASE_SUBJECTS = [s for s, _, _ in setup_repo.HISTORY]
results: list[tuple[bool, str, str]] = []


def check(ok, name, hint=""):
    results.append((bool(ok), name, hint))
    return bool(ok)


def words(t: str) -> int:
    return len(re.findall(r"\w+", t.replace(PLACEHOLDER, "")))


def section(text: str, name: str) -> str:
    m = re.search(rf"^##[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def git(*args: str, binary: bool = False):
    p = subprocess.run(["git", *args], cwd=REPO, capture_output=True, timeout=120)
    return p if binary else (p.returncode, p.stdout.decode("utf-8", "replace"))


def extract(rev: str, dest: Path) -> None:
    p = git("archive", "--format=tar", rev, binary=True)
    with tarfile.open(fileobj=io.BytesIO(p.stdout)) as tf:
        tf.extractall(dest)


def run_repro(rev: str, test_name: str, test_text: str) -> tuple[int, str]:
    with tempfile.TemporaryDirectory() as t:
        d = Path(t)
        extract(rev, d)
        (d / "tests").mkdir(exist_ok=True)
        (d / "tests" / test_name).write_text(test_text, encoding="utf-8")
        p = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-c", str(d / "pyproject.toml"), "--rootdir", str(d),
                            f"tests/{test_name}"], cwd=d, capture_output=True, text=True, timeout=120)
        return p.returncode, p.stdout + p.stderr


def run_all(rev: str) -> int:
    with tempfile.TemporaryDirectory() as t:
        d = Path(t)
        extract(rev, d)
        return subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-c", str(d / "pyproject.toml"), "--rootdir", str(d), "tests"],
                              cwd=d, capture_output=True, text=True, timeout=120).returncode


def main() -> int:
    have = REPO.exists() and (REPO / ".git").exists()
    check(have, "the production repository exists (work/tally-prod)", "run: python setup_repo.py")
    inc = (ROOT / "INCIDENT.md").read_text(encoding="utf-8") if (ROOT / "INCIDENT.md").exists() else ""
    bad = ""
    if have:
        subjects = git("log", "--reverse", "--format=%s")[1].splitlines()
        check(subjects[:8] == BASE_SUBJECTS, "the original eight commits are intact (history not rewritten)", "do your work in new commits on top")
        bad = git("log", "--format=%H", "-1", "--grep=^Speed up parsing")[1].strip()
        base_head = git("log", "--reverse", "--format=%H")[1].split()[7] if len(subjects) >= 8 else ""
        tracked = git("ls-tree", "-r", "HEAD", "--name-only")[1].split()
        repro = [f for f in tracked if re.fullmatch(r"tests/test_repro\w*\.py", f)]
        check(bool(repro), "a reproducing test tests/test_repro*.py is committed", "write tests/test_repro_cent.py and commit it")
        text = git("show", f"HEAD:{repro[0]}")[1] if repro else ""
        n_tests = len(re.findall(r"^def test_", text, re.M))
        mine = text
        if repro and bad:
            name = Path(repro[0]).name
            rc, out = run_repro(bad, name, mine)
            real = rc != 0 and "AssertionError" in out and not re.search(r"ImportError|ModuleNotFoundError|SyntaxError|NameError", out)
            check(real, "the test FAILS on the bad commit, for the right reason (an assertion about the parsed amount)", (out.strip().splitlines() or [""])[-1])
            rc, out = run_repro(f"{bad}^", name, mine)
            check(rc == 0, "the test PASSES on the commit just before the bad one", (out.strip().splitlines() or [""])[-1])
            rc, out = run_repro("HEAD", name, mine)
            check(rc == 0 and n_tests >= 1, "the test PASSES on HEAD (the fix)", (out.strip().splitlines() or [""])[-1])
        else:
            for n in ("the test FAILS on the bad commit, for the right reason (an assertion about the parsed amount)",
                      "the test PASSES on the commit just before the bad one", "the test PASSES on HEAD (the fix)"):
                check(False, n, "needs the test and the original history")
        check(have and run_all("HEAD") == 0, "the whole test suite passes on HEAD")

        # order: reproduce first, then fix
        later = git("rev-list", "--reverse", f"{base_head}..HEAD")[1].split() if base_head else []
        t_idx = next((i for i, c in enumerate(later) if any(re.fullmatch(r"tests/test_repro\w*\.py", f)
                                                            for f in git("diff-tree", "--no-commit-id", "--name-only", "--diff-filter=A", "-r", c)[1].split())), None)
        f_idx = next((i for i, c in enumerate(later) if any(f.startswith("src/") for f in git("diff-tree", "--no-commit-id", "--name-only", "-r", c)[1].split())), None)
        check(t_idx is not None and f_idx is not None and t_idx < f_idx, "reproduce first: the failing test was committed BEFORE the fix",
              f"test commit #{t_idx}, fix commit #{f_idx}")

        # untouched evidence and a small fix
        same = all(git("rev-parse", f"{base_head}:{f}")[1] == git("rev-parse", f"HEAD:{f}")[1] for f in ("tests/test_money.py", "tests/test_ledger.py", "tests/test_report.py")) if base_head else False
        check(same, "the existing tests were not changed", "add tests in a new file; never edit the old ones to make them pass")
        stat = git("diff", "--numstat", "--ignore-space-at-eol", base_head, "HEAD", "--", "src")[1].splitlines() if base_head else []
        files = [ln.split("\t")[2] for ln in stat if ln.strip()]
        lines = sum(int(a) + int(b) for a, b, _ in (ln.split("\t") for ln in stat if ln.strip()) if a.isdigit() and b.isdigit())
        check(files == ["src/tallypay/money.py"] and lines <= 12, f"the fix is small and focused: only money.py, at most 12 changed lines (yours: {files}, {lines})",
              "no shotgun fixes: do not touch ledger.py or report.py, and do not rewrite the module")
        with tempfile.TemporaryDirectory() as t:
            d = Path(t)
            extract("HEAD", d)
            probe = ("import sys; sys.path.insert(0, 'src')\nfrom tallypay.money import parse_amount as p\n"
                     "cases = [('19.99','USD',1999),('1.15','USD',115),('1.005','KWD',1005),('0.29','USD',29),('4.35','USD',435),('500','JPY',500),('1.500','KWD',1500),('7.25','USD',725)]\n"
                     "print('BAD', [(a,c,p(a,c)) for a,c,w in cases if p(a,c)!=w])\n")
            out = subprocess.run([sys.executable, "-c", probe], cwd=d, capture_output=True, text=True, timeout=60)
            check("BAD []" in out.stdout, "HEAD parses every amount in a wider probe correctly (19.99, 1.15, 1.005 KWD, 0.29, 4.35, ...)", out.stdout.strip() or out.stderr.strip()[-200:])
    else:
        for n in ("the original eight commits are intact (history not rewritten)", "a reproducing test tests/test_repro*.py is committed",
                  "the test FAILS on the bad commit, for the right reason (an assertion about the parsed amount)", "the test PASSES on the commit just before the bad one",
                  "the test PASSES on HEAD (the fix)", "the whole test suite passes on HEAD", "reproduce first: the failing test was committed BEFORE the fix",
                  "the existing tests were not changed", "the fix is small and focused: only money.py, at most 12 changed lines",
                  "HEAD parses every amount in a wider probe correctly (19.99, 1.15, 1.005 KWD, 0.29, 4.35, ...)"):
            check(False, n, "run python setup_repo.py first")

    # ---- the write-up
    secs = ["Summary", "Timeline", "Root cause", "How it was found", "The fix", "Prevention", "What went well"]
    thin = [s for s in secs if words(section(inc, s)) < 15]
    check(bool(inc.strip()) and PLACEHOLDER not in inc and not thin, "INCIDENT.md is written (all seven sections, 15+ words each)",
          ("thin: " + ", ".join(thin)) if thin else "copy INCIDENT.template.md to INCIDENT.md and fill it in")
    rc = section(inc, "Root cause")
    check(bool(bad) and any(h in rc for h in {bad[:n] for n in range(7, 41)}), "the Root cause names the commit that introduced the bug (its hash)", "find it with git bisect; give at least 7 characters of the hash")
    check(re.search(r"bisect", section(inc, "How it was found"), re.I) is not None and re.search(r"test", section(inc, "How it was found"), re.I) is not None,
          "'How it was found' mentions the reproducing test and git bisect")
    check(len(re.findall(r"^\s*(?:[-*]|\d+[.)])\s+\S", section(inc, "Prevention"), re.M)) >= 2, "Prevention lists at least two actions")
    check(re.search(r"\b(stupid|idiot|lazy|careless|incompetent|his fault|her fault|their fault|Lab Author)\b", inc, re.I) is None, "the report is blameless (no names or blame words)",
          "describe the system and the process, not a person")

    passed = sum(1 for ok, _, _ in results if ok)
    for ok, name, hint in results:
        print(("✔ " if ok else "✘ ") + name + ("" if ok or not hint else f"\n    hint: {hint}"))
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
