"""Maintainer check (not a lesson): do the published solutions really pass their labs?

    python tools/check_solutions.py [part of a lesson path ...]

For every lesson it copies the lab to a temporary folder, writes the files that solutions.md publishes
(a file is a code block after a heading or line that names it, such as "## Reference `SPEC.md`"), follows
the lab's git steps, and runs the lab's own check.py, which must pass completely.
Where a solution describes a small edit in words, the matching recipe below makes that edit.
Needs git, pytest, ruff, mypy and build, and a network connection for the M01 labs that build environments.
"""
import concurrent.futures, itertools, os, pathlib, re, shlex, shutil, subprocess, sys, tempfile, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
IGN = shutil.ignore_patterns("__pycache__", ".pytest_cache", ".ruff_cache", ".mypy_cache", "*.egg-info", ".venv", "work", "playground", "review", "repo")
NAMED = re.compile(r"`([\w./-]+\.(?:py|md|toml|json|ya?ml|csv|txt|in)|[\w./-]*pre-commit)`")
PY = sys.executable


def blocks(text):
    """Yield (file name or None, language, body) for each fenced block."""
    lines, i, name = text.splitlines(), 0, None
    while i < len(lines):
        m = re.match(r"^(`{3,})(\w*)\s*$", lines[i])
        if m:
            j = i + 1
            while lines[j].rstrip() != m[1]:
                j += 1
            yield name, m[2], "\n".join(lines[i + 1:j]) + "\n"
            i, name = j + 1, None
            continue
        if lines[i].startswith("#") or re.match(r"^(?:\w+ )?(?:\w+: )?`[^`]+`.{0,60}:?.*$", lines[i]):
            n = NAMED.search(lines[i])
            name = n[1] if n else None
        i += 1


def solutions(lesson):
    return next(p for p in (lesson / "lab/solutions.md", lesson / "solutions.md") if p.exists())  # the handbook keeps its own in lab/


class Lab:
    """A temporary copy of one lab, plus the files its solutions.md publishes."""

    def __init__(self, lesson, tmp):
        self.dir = tmp / "lab"
        shutil.copytree(lesson / "lab", self.dir, ignore=IGN)
        for f in self.dir.rglob("*"):  # a Windows checkout has CRLF line ends; the published patches have LF
            if f.is_file() and f.suffix in (".py", ".md", ".toml", ".txt", ".csv"):
                f.write_bytes(f.read_bytes().replace(b"\r\n", b"\n"))
        self.text = solutions(lesson).read_text(encoding="utf-8")
        self.blocks = list(blocks(self.text))
        self.files = {}
        for name, lang, body in self.blocks:
            if name and lang != "diff":
                self.files.setdefault(name, body)
        self.env = dict(os.environ, PYTHONPATH=str(self.dir / "src"), PYTHONIOENCODING="utf-8",
                        PYTHONDONTWRITEBYTECODE="1",  # edits within one second can leave a stale .pyc in use
                        GIT_AUTHOR_NAME="Lab", GIT_AUTHOR_EMAIL="lab@example.invalid", GIT_COMMITTER_NAME="Lab",
                        GIT_COMMITTER_EMAIL="lab@example.invalid", GIT_CONFIG_COUNT="1",
                        GIT_CONFIG_KEY_0="core.autocrlf", GIT_CONFIG_VALUE_0="false")

    def run(self, *cmd, cwd=".", ok=True, stdin=None, env=None):
        r = subprocess.run([str(c) for c in cmd], cwd=self.dir / cwd, env={**self.env, **(env or {})}, input=stdin,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=400)
        if ok and r.returncode != 0:
            raise RuntimeError(f"{' '.join(map(str, cmd))} failed:\n{(r.stdout + r.stderr)[-1500:]}")
        return r.stdout + r.stderr

    def git(self, *args, cwd="."):
        return self.run("git", *args, cwd=cwd)

    def commit(self, message, cwd="."):
        self.git("add", "-A", cwd=cwd)
        self.git("commit", "-q", "--allow-empty", "-m", message, cwd=cwd)

    def baseline(self):
        self.git("init", "-q", "-b", "main")
        self.commit("baseline")

    def write(self, name, body=None, at=None):
        target = self.dir / (at or name)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(self.files[name] if body is None else body, encoding="utf-8", newline="\n")

    def write_all(self, *but):
        for name in self.files:
            if name not in but:
                self.write(name)

    def edit(self, name, *pairs):
        p = self.dir / name
        s = p.read_text(encoding="utf-8")
        for old, new in pairs:
            if s.count(old) < 1:
                raise RuntimeError(f"{name}: text to edit not found: {old[:60]!r}")
            s = s.replace(old, new, 1)
        p.write_text(s, encoding="utf-8", newline="\n")

    def code(self, contains, lang="python"):
        """A published block that names no file: find it by something it contains."""
        found = [b for _, la, b in self.blocks if la == lang and contains in b]
        if len(found) != 1:
            raise RuntimeError(f"{len(found)} {lang} blocks contain {contains!r}")
        return found[0]

    def notes(self, name):
        """Notes published as a quote ("> **Heading.** text") become a file with real headings."""
        part = self.text.split(f"`{name}`", 1)[1]
        quote = re.search(r"(?:^>.*\n)+", part, flags=re.M)[0]
        body = re.sub(r"^> ?", "", quote, flags=re.M)
        self.write(name, "# Notes\n\n" + re.sub(r"^\*\*(.+?)\.\*\* ", r"## \1\n", body, flags=re.M))


CLI = "src/tally/cli.py"
LIST = '    sub.add_parser("list", help="show all expenses")\n'


def replace_function(lab, path, name, new):
    p = lab.dir / path
    s, n = re.subn(rf"^def {name}\(.*?(?=^\S|\Z)", lambda _: new.strip("\n") + "\n\n\n", p.read_text(encoding="utf-8"), count=1, flags=re.M | re.S)
    assert n == 1, f"{name} not found in {path}"
    p.write_text(s, encoding="utf-8", newline="\n")


# ---- recipes: only for labs that need more than "write the published files" ----
def m0101(lab):
    lab.write("src/essentials.py")
    model = re.search(r"^> \*\*add_tag\.\*\* (.+)$", lab.text, flags=re.M)[1]  # one entry is published as a model
    names = "clean_names word_counts parse_amount format_cents Ledger chunk safe_int read_lines group_by add_tag".split()
    lab.write("ESSENTIALS.md", "".join(f"## {n}\n{model}\n\n" for n in names))
    lab.write("TRACEBACKS.md", "\n".join(re.findall(r"^\|.*$", lab.text.split("## Reference `TRACEBACKS.md`")[1], flags=re.M)))


def venv_python(lab, folder="."):
    lab.run(PY, "-m", "venv", ".venv", cwd=folder)
    return (lab.dir / folder / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")).absolute()  # not resolve(): on Linux that leaves the environment


def m0102(lab):  # the pip route described under the uv one
    py = venv_python(lab)
    lab.edit("pyproject.toml", ("dependencies = []", 'dependencies = ["tallyfmt>=2"]'))
    lab.write("requirements.txt", "./packages/tallyfmt-2.0\n-e .\npytest>=8\n")
    lab.run(py, "-m", "pip", "install", "-q", "-r", "requirements.txt")
    lab.notes("ENV_NOTES.md")


def m0103(lab):
    flat, src = lab.dir / "flat", "project/src/tally/"
    lab.write("pyproject.toml", at="project/pyproject.toml")
    lab.write(src + "__init__.py", '"""Tally: split an expense between people, in whole cents."""\n')
    lab.write(src + "money.py", (flat / "money.py").read_text(encoding="utf-8"))
    lab.write(src + "cli.py", (flat / "tally.py").read_text(encoding="utf-8").replace("from money import", "from tally.money import"))
    lab.write(src + "__main__.py", "from tally.cli import main\n\nraise SystemExit(main())\n")
    tests = (flat / "test_tally.py").read_text(encoding="utf-8")
    tests = re.sub(r"^.*(sys\.path|import sys|import os\b|from pathlib|import pathlib).*\n", "", tests, flags=re.M)
    tests = re.sub(r"^from money ", "from tally.money ", re.sub(r"^from tally ", "from tally.cli ", tests, flags=re.M), flags=re.M)
    lab.write("project/tests/test_tally.py", tests)
    lab.write("project/README.md", "# Tally\n\nSplit an expense between people, in whole cents.\n")
    lab.write("project/.gitignore", ".venv/\n__pycache__/\n*.egg-info/\ndist/\nbuild/\n.pytest_cache/\n")
    lab.notes("LAYOUT_NOTES.md")


def m0104(lab):
    body = lab.files["ledger.py"]
    body = re.sub(r"^((?:def|class) (\w+).*:(?: *#.*)?)$", r'\1\n    """\2: see the lesson."""\n', body, flags=re.M)  # "with docstrings added"
    lab.write("src/ledgerlab/ledger.py", body)
    lab.notes("TYPES.md")


def m0105(lab):
    lab.write_all()
    lab.notes("TEST_NOTES.md")


def m0106(lab):
    lab.write("DECISIONS.md")
    p = lab.dir / "pyproject.toml"
    p.write_text(p.read_text(encoding="utf-8").rstrip() + "\n\n" + lab.files["pyproject.toml"], encoding="utf-8")
    pkg = "src/qualitylab/"
    stats, report = [next(f for f in (lab.dir / pkg).glob("*.py") if k in f.read_text(encoding="utf-8")) for k in ("def mean", "def summary")]
    rel = lambda f: f.relative_to(lab.dir).as_posix()
    lab.edit(rel(stats), ("import sys\nimport os\nfrom typing import List, Optional\n\n", ""), ("List[int]) -> Optional[float]", "list[int]) -> float | None"),
             ("List[int], n: int = 3, seen=[]) -> List[int]", "list[int], n: int = 3, seen: list[int] | None = None) -> list[int]"),
             ("    ordered = ", "    skip = seen or []\n    ordered = "), ("v not in seen]", "v not in skip]"),
             ("label(id: int, type: str)", "label(number: int, kind: str)"), ('"{}:{}".format(type, id)', 'f"{kind}:{number}"'))
    lab.edit(rel(report), ('    return "mean " + str(round(m, 1))', '    shown = "none" if m is None else str(round(m, 1))\n    return "mean " + shown'))
    lab.write("checks.py", 'import subprocess\nimport sys\n\nCOMMANDS = [["ruff", "check", "src", "tests"], ["ruff", "format", "--check", "src", "tests"], ["mypy", "src"], ["pytest", "-q"]]\n'
              "codes = [subprocess.run([sys.executable, \"-m\", *c]).returncode for c in COMMANDS]\nsys.exit(1 if any(codes) else 0)\n")
    lab.run(PY, "-m", "ruff", "check", "--fix", "src", "tests")
    lab.run(PY, "-m", "ruff", "format", "src", "tests")


def m0107(lab):
    lab.run(PY, "setup_repo.py")
    w = "playground/work"
    first = lab.git("rev-list", "--max-parents=0", "HEAD", cwd=w).strip()
    lab.git("reset", "--soft", first, cwd=w)
    lab.git("reset", cwd=w)
    lab.write(w + "/.gitignore", lab.code("# secrets and local config", "text"))
    for line in lab.code("git add .gitignore", "bash").splitlines():
        if line.startswith("# create"):
            lab.write(w + "/src/notes/search.py", '"""Search notes."""\n\n\ndef search(notes: list[str], term: str) -> list[str]:\n    return [n for n in notes if term.lower() in n.lower()]\n')
        elif line.startswith("git"):
            lab.run(*shlex.split(line.split("   #")[0]), cwd=w)
    lab.write("SECRET_NOTE.md")


def m0108(lab):
    old = (lab.dir / "tally/pyproject.toml").read_text(encoding="utf-8")
    lab.write("tally/pyproject.toml", lab.files["pyproject.toml"] + "\n" + old[old.index("[project.scripts]"):])
    lab.write("src/tally/__init__.py", at="tally/src/tally/__init__.py")
    lab.write("CHANGELOG.md", at="tally/CHANGELOG.md")
    lab.write("tally/MANIFEST.in", "include CHANGELOG.md\n")
    lab.write("tally/.gitignore", ".venv/\n__pycache__/\n.pytest_cache/\n*.egg-info/\nbuild/\ndist/\n")
    lab.write("tally/LICENSE", (ROOT / "LICENSE").read_text(encoding="utf-8"))
    lab.write("RELEASE_CHECKLIST.md")
    lab.run(PY, "-m", "build", cwd="tally")


def m0109(lab):  # "derived from the good sample, renamed, with two commits and a HEALTH.md"
    shutil.copytree(lab.dir / "samples/good", lab.dir / "my_project", ignore=IGN)
    new = lab.dir / "my_project"
    (new / "src/goodtool").rename(new / "src/wordtool")
    for f in new.rglob("*"):
        if f.is_file():
            f.write_text(f.read_text(encoding="utf-8").replace("goodtool", "wordtool"), encoding="utf-8", newline="\n")
    lab.git("init", "-q", "-b", "main", cwd="my_project")
    lab.commit("Add wordtool", cwd="my_project")
    lab.edit("my_project/README.md", ("\n", "\n\nSee AGENTS.md for how to work here.\n"))
    lab.commit("Mention AGENTS.md in the README", cwd="my_project")
    lab.write("HEALTH.md")


def m0302(lab):
    lab.baseline()
    lab.write_all()
    lab.write("tests/test_shares_spec.py", (lab.dir / "edge-tests/test_edge_cases.py").read_text(encoding="utf-8"))
    for f in (lab.dir / "edge-tests").glob("*.py"):
        lab.write(f"tests/{f.name}", f.read_text(encoding="utf-8"))
    lab.commit("engineered round")


def m0303(lab):
    lab.baseline()
    lab.write("NOTES.md", "# My notes\n\n- Next I want to add a per-person total to the list command, with tests written first.\n")
    lab.git("switch", "-q", "-c", "tidy-up")
    lab.git("stash", "-u")
    lab.run(PY, "scripts/apply_bad_change.py")
    out = lab.run(PY, "-m", "pytest", "-q", ok=False)
    assert "2 failed, 10 passed" in out, out[-300:]
    lab.commit("agent: tidy up (raw)")
    lab.edit("src/tally/expenses.py", ("amount_cents < 0", "amount_cents <= 0"))
    lab.edit(CLI, ("return 1\n", "return 2\n"))
    lab.commit("keep formatting, revert behaviour changes")
    lab.git("stash", "pop")
    lab.commit("add my notes")
    lab.write("REVIEW.md")
    lab.commit("add review")


def m0401(lab):  # the published table and its notes on the debatable ones, in the lab's format
    lines = [f"{t}: {a} — {why}" for t, a, why in re.findall(r"^\| (T\d+) \| \**(vibe|engineer)\** \| (.+?) \|$", lab.text, flags=re.M)]
    lines += [f"{t}: engineer — {why}" for t, why in re.findall(r"^- \*\*(T\d+) \(.*?\)\.\*\* (.+)$", lab.text, flags=re.M)]
    factor = re.search(r"^\*\*The one factor\.\*\* (.+)$", lab.text, flags=re.M)[1]
    lab.write("DECISIONS.md", "# My decisions\n\n" + "\n".join(lines) + "\n\n## The one factor that decides it for me\n\n" + factor + "\n")


def m0402(lab):
    lab.write_all()
    lab.write("src/tally/export.py", lab.code("def export_balances_csv"))


def m0403(lab):
    lab.write_all()
    lab.write("runs/run4_overloaded.py", lab.code("return 0\n"))
    kept = lab.files["runs/run1.py"]
    lab.write("src/tally/amounts.py", kept)


def m0404(lab):
    lab.baseline()
    lab.run(PY, "setup_branches.py")
    lab.write("REVIEW.md")


def m0501(lab):
    lab.write_all()
    lab.write("src/tally/settle.py", lab.code("def settle_up"))
    lab.write("tests/test_reference.py", (lab.dir / "holdout/test_reference.py").read_text(encoding="utf-8"))


def m0502(lab):  # the reference commits of cards 1 and 2
    lab.baseline()
    lab.write("TASKS.md")
    lab.commit("Plan: task cards")
    lab.edit("src/tally/expenses.py", ("    amount_cents: int\n", '    amount_cents: int\n    currency: str = "USD"\n'))
    lab.write("tests/test_currency_field.py", 'from tally.expenses import Expense, load\n\n\ndef test_default_and_old_files(tmp_path):\n    assert Expense("A", "x", 1).currency == "USD"\n'
              '    f = tmp_path / "old.json"\n    f.write_text(\'[{"payer": "A", "description": "x", "amount_cents": 5}]\', encoding="utf-8")\n    assert load(f)[0].currency == "USD"\n')
    lab.commit("Task 1: add currency to Expense")
    lab.write("src/tally/rates.py", 'RATES = {"USD": 100, "EUR": 110, "GBP": 125}\n\n\ndef convert(cents: int, source: str, target: str) -> int:\n    if source not in RATES or target not in RATES:\n'
              '        raise ValueError("unknown currency")\n    return (2 * cents * RATES[source] + RATES[target]) // (2 * RATES[target])\n')
    lab.write("tests/test_rates.py", 'import pytest\n\nfrom tally.rates import convert\n\n\ndef test_convert():\n    assert convert(1000, "EUR", "USD") == 1100\n    assert convert(7, "USD", "USD") == 7\n'
              '    with pytest.raises(ValueError):\n        convert(1, "XXX", "USD")\n')
    lab.commit("Task 2: add convert()")


def m0503(lab):
    lab.write_all()
    lab.write("CLAUDE.md", "@AGENTS.md\n")
    p = lab.dir / "data/currencies.csv"
    p.write_text(p.read_text(encoding="utf-8").rstrip() + "\nJPY,¥,0\n", encoding="utf-8", newline="\n")
    lab.run(PY, "tasks.py", "gen")


def m0504(lab):
    lab.baseline()
    lab.write("CONTEXT.md")
    lab.write("HANDOFF.md")
    for run in ("a", "b", "c"):  # three hand-made patches, as the solution says
        replace_function(lab, CLI, "cents_to_dollars", lab.code("def cents_to_dollars"))
        if run == "b":  # the reference table says run B touched two files
            lab.edit("src/tally/report.py", ("from tally.cli import", "# uses the shared formatter\nfrom tally.cli import"))
        lab.git("add", "-A")
        lab.write(f"runs/{run}.patch", lab.git("diff", "--cached", "--", "src"))
        if run != "c":
            lab.git("reset", "-q")
            lab.git("checkout", "--", "src")


def m0505(lab):
    lab.write("PLAN.md")
    lab.write("PROMPT.md")
    replace_function(lab, "src/tally/balances.py", "balances", lab.code("equal_shares = {p: 1"))


def total_command(lab, at="."):
    lab.edit(f"{at}/{CLI}", (LIST, LIST + '    sub.add_parser("total", help="print the total")\n'),
             ("    else:\n        for e in", '    elif args.command == "total":\n        print(cents_to_dollars(total_cents(expenses)))\n    else:\n        for e in'))


def m0506(lab):
    lab.write_all()
    lab.write(".claude/settings.json", lab.code("PostToolUse", "json"))
    lab.write(".githooks/pre-commit", lab.code("ruff check", "sh"))
    total_command(lab)


def m0601(lab):
    lab.write("tests/test_settle_spec.py")
    lab.run(PY, "check.py", "--lock")
    lab.write("src/tally/settle.py")


def m0602(lab):
    lab.write("tests/test_manual_findings.py")
    rows = [ln for ln in lab.text.split("## Lab: scenarios")[1].split("## Lab")[0].splitlines() if ln.startswith("|")]
    lab.write("SCENARIOS.md", "# Scenarios\n\n" + "\n".join(rows) + "\n")
    lab.write("fix.diff", lab.code("--- a/src/tally/cli.py", "diff"))
    lab.git("init", "-q")
    lab.git("apply", "fix.diff")


def append_config(lab, marker):
    p = lab.dir / "pyproject.toml"
    p.write_text(p.read_text(encoding="utf-8").rstrip() + "\n\n" + lab.code(marker, "toml"), encoding="utf-8")


def m0603(lab):
    lab.write_all()
    append_config(lab, "[tool.ruff]")


def m0604(lab):
    lab.baseline()
    lab.write_all()
    lab.write(".env", "TALLY_API_KEY=sk-FAKE-for-lab-only\n")
    if ".env" not in (lab.dir / ".gitignore").read_text(encoding="utf-8").split():
        p = lab.dir / ".gitignore"
        p.write_text(p.read_text(encoding="utf-8").rstrip() + "\n.env\n", encoding="utf-8")


def m0606(lab):
    lab.run(PY, "setup_repo.py")
    lab.write_all()
    lab.git("checkout", "-q", "HEAD~1", "--", "tests/test_summary.py", cwd="repo")
    lab.write("repo/src/tally/summary.py", lab.code("def fair_share"))


def m0607(lab):
    lab.run(PY, "setup_pr.py")
    lab.write("REVIEW.md")


def m0608(lab):  # "plain" gets six working patches, "rules" four of them; no agent is involved
    def patch(task, at):
        cli, exp = f"{at}/{CLI}", f"{at}/src/tally/expenses.py"
        if task == "t1_negative_format":
            lab.edit(cli, ('    return f"{cents // 100}.{cents % 100:02d}"', '    sign = "-" if cents < 0 else ""\n    return f"{sign}{abs(cents) // 100}.{abs(cents) % 100:02d}"'))
        elif task == "t2_total_command":
            total_command(lab, at)
        elif task == "t3_empty_file":
            lab.edit(exp, ("if not path.exists():", "if not path.exists() or not path.read_text(encoding=\"utf-8\").strip():"))
        elif task == "t4_sorted_list":
            lab.edit(cli, (LIST, '    lst = sub.add_parser("list", help="show all expenses")\n    lst.add_argument("--sort", choices=["amount"])\n'),
                     ("        for e in expenses:", '        for e in sorted(expenses, key=lambda x: -x.amount_cents) if args.sort else expenses:'))
        elif task == "t5_totals_by_payer":
            with open(lab.dir / exp, "a", encoding="utf-8") as f:
                f.write("\n\ndef totals_by_payer(expenses: list[Expense]) -> dict[str, int]:\n    out: dict[str, int] = {}\n    for e in expenses:\n        out[e.payer] = out.get(e.payer, 0) + e.amount_cents\n    return out\n")
        else:
            lab.edit(cli, (LIST, LIST + '    sub.add_parser("remove", help="delete one").add_argument("n")\n'),
                     ("    else:\n        for e in", '    elif args.command == "remove":\n        if not args.n.isdigit() or not 1 <= int(args.n) <= len(expenses):\n            print(f"error: no expense {args.n!r}", file=sys.stderr)\n            return 2\n'
                      '        gone = expenses.pop(int(args.n) - 1)\n        save(args.file, expenses)\n        print(f"removed: {gone.payer} {gone.description}")\n    else:\n        for e in'))
    tasks = sorted(p.name for p in (lab.dir / "tasks").iterdir() if p.is_dir())
    for label, note, attempts, n in (("plain", "no instruction file at all", 2, 6), ("rules", "a short AGENTS.md", 1, 4)):
        for i, task in enumerate(tasks):
            lab.run(PY, "bench.py", "start", label, task, "--note", note)
            if i < n:
                patch(task, f"runs/{label}/{task}")
            lab.run(PY, "bench.py", "finish", label, task, "--attempts", attempts)
    lab.write("EVAL.md")


def m0703(lab):
    lab.baseline()
    code = lab.code("def category_totals")
    lab.write("PLAN.md")
    lab.write("PROGRESS.md")
    lab.write("src/tally/categories.py", code)
    lab.commit("S1: categorize")
    lab.edit(CLI, (LIST, '    lst = sub.add_parser("list", help="show all expenses")\n    lst.add_argument("--category")\n'),
             ("    else:\n        for e in", "    else:\n        if args.category:\n            expenses = [e for e in expenses if categorize(e.description) == args.category]\n        for e in"),
             ("from tally.expenses import", "from tally.categories import categorize, category_totals\nfrom tally.expenses import"))
    lab.commit("S2: list --category")
    lab.edit(CLI, ('    lst = sub', '    sub.add_parser("categories", help="totals per category")\n    lst = sub'),
             ("    else:\n        if args.category", '    elif args.command == "categories":\n        for name, cents in sorted(category_totals(expenses).items(), key=lambda kv: (-kv[1], kv[0])):\n'
              '            print(f"{name}: {cents_to_dollars(cents)}")\n    else:\n        if args.category'))
    lab.commit("S3: categories command")


def m0704(lab):
    lab.run(PY, "make_db.py")
    lab.write("TOOLS.md")
    lab.write("tests/test_real_data.py")


def m0705(lab):
    lab.run(PY, "setup_repo.py", "--scripted")
    w = "work/proj"
    lab.git("merge", "-q", "feature-a", cwd=w)
    lab.run("git", "merge", "feature-b", cwd=w, ok=False)
    p = lab.dir / w / CLI
    s = p.read_text(encoding="utf-8")
    parser, loop = lab.files["cli.py"].split("    ...\n")
    s, n = re.subn(r"^    lst = sub.*?\n(?:<<<<<<<.*?>>>>>>>[^\n]*\n)", lambda _: parser, s, flags=re.M | re.S)
    s, k = re.subn(r"<<<<<<<.*?>>>>>>>[^\n]*\n(?:        for e in shown:\n)?", lambda _: loop, s, flags=re.S)
    assert (n, k) == (1, 1), (n, k, s)
    p.write_text(s, encoding="utf-8", newline="\n")
    lab.commit("Merge feature-b into main, resolve cli.py: both options, sort then limit", cwd=w)
    lab.git("worktree", "remove", "../proj-a", cwd=w)
    lab.git("worktree", "remove", "../proj-b", cwd=w)
    lab.write("MERGE_LOG.md")


def m0706(lab):
    lab.run(PY, "setup_repo.py")
    lab.write_all()


def m0707(lab):
    lab.write("CHECKPOINTS.md")
    lab.run(PY, "release.py", stdin="approve Hana\n" * 5)


def m0802(lab):
    lab.write_all(CLI)
    parser, branch = lab.files[CLI].split("    ...\n")
    lab.edit(CLI, (LIST, LIST + parser), ("    else:\n        for e in", branch + "    else:\n        for e in"))


def m0803(lab):
    lab.write("fix.py", lab.code("Apply the reference fixes"))
    lab.run(PY, "fix.py")
    lab.write("REVIEW.md")


def m0804(lab):
    lab.write("WALKTHROUGH.md")
    lab.write("answers.txt", "\n".join(re.search(r"^1: C.*$", lab.text, flags=re.M)[0].rstrip(".").split(", ")) + "\n")


def m0805(lab):
    lab.write("LEARNING_LOG.md")
    replace_function(lab, CLI, "cents_to_dollars", lab.code("def cents_to_dollars"))


def m0902(lab):  # the reference's own commit order
    lab.baseline()
    for message, names in (("Add SPEC.md and AGENTS.md", ["SPEC.md", "AGENTS.md"]), ("Add failing API tests (tests first)", ["tests/test_api.py"]),
                           ("Implement the API", ["src/tally/api.py"]), ("Add CI, tasks and release notes", [".github/workflows/ci.yml", "TASKS.md", "RELEASE_NOTES.md"])):
        for n in names:
            lab.write(n)
        lab.commit(message)
    lab.git("tag", "-a", "v0.1.0", "-m", "first release")


def m0903(lab):
    lab.baseline()
    lab.write("tests/test_characterisation.py")
    lab.commit("Pin today's behaviour")
    script = lab.code("Apply the reference feature")
    lab.run(PY, "-c", script)
    lab.write("CODEBASE_MAP.md")
    lab.write("CHANGES.md")
    lab.commit("Add the monthly report")


def m0904(lab):
    lab.run(PY, "setup_repo.py")
    w = "work/tally-prod"
    env = {"PYTHONPATH": str(lab.dir / w / "src")}
    lab.write("tests/test_repro_cent.py", at=w + "/tests/test_repro_cent.py")
    first = lab.git("rev-list", "--max-parents=0", "HEAD", cwd=w).strip()
    lab.git("bisect", "start", "HEAD", first, cwd=w)
    out = lab.run("git", "bisect", "run", PY, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_repro_cent.py", cwd=w, env=env)
    found = lab.git("rev-parse", "refs/bisect/bad", cwd=w).strip()  # not the printed sentence: its wording depends on the git version
    lab.git("bisect", "reset", cwd=w)
    assert "Speed up parsing: avoid Decimal" in lab.git("show", "-s", "--format=%s", found, cwd=w), out[-1200:]
    lab.commit("Add a failing test for bug 4412", cwd=w)
    lab.edit(w + "/src/tallypay/money.py", ("    return int(float(text) * 10**exp)  # faster: no Decimal", "    return int((Decimal(text) * 10**exp).to_integral_value())"),
             ('never floats."""\n', 'never floats."""\nfrom decimal import Decimal\n'))
    lab.commit("Parse amounts with Decimal again", cwd=w)
    lab.write("tests/test_money_precision.py", at=w + "/tests/test_money_precision.py")
    lab.commit("Pin dinar precision", cwd=w)
    lab.write("INCIDENT.md", lab.files["INCIDENT.md"].replace("35e4a83", found[:7]))


def default(lab):
    lab.write_all()


def number(lesson):
    m = re.match(r"m(\d\d)", lesson.parent.name if lesson.name[:1].isdigit() else lesson.name)
    return f"m{m[1]}{lesson.name[:2]}" if lesson.name[:1].isdigit() else f"m{m[1]}lab"


def check(lesson):
    rel, start = lesson.relative_to(ROOT).as_posix(), time.time()
    with tempfile.TemporaryDirectory(prefix="cs_", ignore_cleanup_errors=True) as tmp:
        try:
            lab = Lab(lesson, pathlib.Path(tmp).resolve())
            globals().get(number(lesson), default)(lab)
            out = lab.run(PY, "check.py", ok=False)
        except Exception as err:
            return rel, False, f"{type(err).__name__}: {err}"
    m = re.findall(r"(\d+)\s*/\s*(\d+)(?: checks| *$)", out, flags=re.M)
    got = "/".join(m[-1]) if m else "no score"
    ok = bool(m) and m[-1][0] == m[-1][1]
    claims = set(re.findall(r"(?:Score: |check\.py`[^.\n]{0,40}?)`?(\d+/\d+)", solutions(lesson).read_text(encoding="utf-8")))
    if ok and claims and got not in claims:
        ok, out = False, f"solutions.md claims {sorted(claims)}, the check says {got}"
    return rel, ok, f"{got}  ({time.time() - start:.0f} s)" if ok else out[-2500:]


def capstone():
    start = time.time()
    with tempfile.TemporaryDirectory(prefix="cs_", ignore_cleanup_errors=True) as tmp:
        repo = pathlib.Path(tmp).resolve() / "ref"
        env = dict(os.environ, PYTHONPATH=str(repo / "src"), PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
        for args, cwd in (([str(ROOT / "capstone/reference_solution/build_history.py"), str(repo)], ROOT), (["check.py"], repo)):
            r = subprocess.run([PY, *args], cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
            if r.returncode:
                return "capstone", False, (r.stdout + r.stderr)[-2500:]
    good = "21/21 checks passed" in r.stdout
    return "capstone", good, f"21/21  ({time.time() - start:.0f} s)" if good else r.stdout[-2500:]


def main():
    lessons = sorted(p.parent.parent for p in ROOT.glob("m[01]*/**/lab/check.py"))
    lessons = [x for x in lessons if not sys.argv[1:] or any(a in x.relative_to(ROOT).as_posix() for a in sys.argv[1:])]
    whole = not sys.argv[1:] or any(a in "capstone" for a in sys.argv[1:])
    failed = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as pool:
        extra = [pool.submit(capstone)] if whole else []
        for rel, ok, detail in itertools.chain(pool.map(check, lessons), (f.result() for f in extra)):
            print(("ok   " if ok else "FAIL ") + rel + "  " + detail, flush=True)
            if not ok and os.environ.get("GITHUB_ACTIONS"):  # shown on the run's summary page
                bad = "\n".join(x for x in detail.splitlines() if "✔" not in x)[-1500:]
                print(f"::error title={rel}::" + bad.replace("%", "%25").replace("\n", "%0A"), flush=True)
            failed += not ok
    total = len(lessons) + whole
    print(f"\n{total} published solutions run; {failed} problem(s)")
    return 1 if failed or not total else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
