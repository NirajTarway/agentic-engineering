"""Maintainer check for the whole course (not a lesson): python tools/validate_course.py

For every lesson it verifies that the required files exist, that the *starter* lab
fails its own check.py with the score the lesson documents, that relative Markdown links
resolve, and that no key-like strings are committed. Standard library only.
It does NOT run the published solutions: tools/check_solutions.py does that.
"""
import concurrent.futures, importlib.util, os, pathlib, re, shutil, subprocess, sys, tempfile

# without these, some starters score lower, which looks like a broken lesson
missing = [t for t in ("pytest", "ruff", "mypy") if importlib.util.find_spec(t) is None]
if missing: sys.exit(f"Not checked: first run pip install {' '.join(missing)}")

ROOT = pathlib.Path(__file__).resolve().parent.parent
# starter score per lesson, as quoted in the lab READMEs (measured with the lab's own src on PYTHONPATH, and with pytest, ruff and mypy installed)
EXPECTED = {
 "m02-handbook": (0, 8),
 "m01-python/01-python-essentials": (4, 16), "m01-python/02-environments-and-dependencies": (3, 14),
 "m01-python/03-a-modern-project": (1, 17), "m01-python/04-typed-readable-python": (1, 17),
 "m01-python/05-testing-with-pytest": (2, 16), "m01-python/06-code-quality-ruff-and-mypy": (4, 14),
 "m01-python/07-git-and-github-for-projects": (0, 2), "m01-python/08-packaging-and-distribution": (1, 15),
 "m01-python/09-start-a-project-the-agentic-way": (3, 8),
 "m03-setup/01-choosing-an-agentic-editor": (2, 3), "m03-setup/02-the-same-task-twice": (0, 5),
 "m03-setup/03-git-as-your-safety-net": (4, 12),
 "m04-introduction/01-what-agentic-engineering-is": (1, 13), "m04-introduction/02-the-agentic-sdlc": (1, 11),
 "m04-introduction/03-how-a-coding-agent-works": (1, 7), "m04-introduction/04-the-engineers-job": (2, 11),
 "m05-spec-context/01-writing-specs-and-acceptance-criteria": (1, 5), "m05-spec-context/02-small-scoped-tasks": (2, 10),
 "m05-spec-context/03-repo-instruction-files": (2, 7), "m05-spec-context/04-context-engineering": (1, 7),
 "m05-spec-context/05-plan-before-you-build": (8, 10), "m05-spec-context/06-reusable-know-how": (2, 8),
 "m06-harnesses-loops/01-tests-as-definition-of-done": (1, 9), "m06-harnesses-loops/02-agentic-manual-testing": (5, 16),
 "m06-harnesses-loops/03-static-checks": (4, 15), "m06-harnesses-loops/04-sandboxes-and-permissions": (5, 18),
 "m06-harnesses-loops/05-ci-gates": (2, 20), "m06-harnesses-loops/06-loops-and-stop-conditions": (0, 13),
 "m06-harnesses-loops/07-reviewing-agent-work": (0, 13), "m06-harnesses-loops/08-evaluating-your-agent-setup": (0, 7),
 "m07-orchestration/01-when-one-agent-isnt-enough": (1, 16), "m07-orchestration/02-sub-agents-and-leader-worker": (1, 23),
 "m07-orchestration/03-shared-state": (2, 17), "m07-orchestration/04-tools-and-mcp-in-practice": (6, 17),
 "m07-orchestration/05-parallel-agents-worktrees": (0, 6), "m07-orchestration/06-agents-in-automation": (1, 18),
 "m07-orchestration/07-human-approval-checkpoints": (0, 22), "m07-orchestration/08-your-own-agent-workflow": (0, 16),
 "m08-risk/01-security-and-prompt-injection": (3, 10), "m08-risk/02-cost": (1, 12), "m08-risk/03-quality-risks": (0, 12),
 "m08-risk/04-understanding-code": (1, 11), "m08-risk/05-skills-sharp": (2, 12), "m08-risk/06-teams-and-governance": (0, 15),
 "m09-practice/01-case-study-ai-odyssey": (3, 10), "m09-practice/02-greenfield-service": (1, 21),
 "m09-practice/03-brownfield-change": (2, 12), "m09-practice/04-debugging-and-incidents": (1, 16),
 "m10-operations/01-deploying-what-an-agent-built": (0, 12),
 "m10-operations/02-releases-you-can-undo": (0, 12),
 "m10-operations/03-code-you-can-operate": (1, 12),
 "m10-operations/04-an-agent-on-call": (0, 11),
 "m10-operations/05-maintenance-with-agents": (0, 10),
}
REQUIRED = ["README.md", "exercises.md", "solutions.md", "lab/README.md", "lab/check.py"]
IGN = shutil.ignore_patterns("__pycache__", ".pytest_cache", "*.egg-info", ".venv", "work")
bad = []

def fail(msg): bad.append(msg); print("FAIL", msg)

HANDBOOK = "m02-handbook"
lessons = sorted(p.parent for p in ROOT.glob("m[01]*/*/lab/check.py"))
lessons = [p.parent for p in lessons] + [ROOT / HANDBOOK]  # the handbook has one shared lab, at m02-handbook/lab
if {str(p.relative_to(ROOT)).replace("\\", "/") for p in lessons} != set(EXPECTED):
    fail("lesson list differs from EXPECTED table: update tools/validate_course.py")


def check_lesson(les):
    rel = str(les.relative_to(ROOT)).replace("\\", "/")
    for f in (["README.md", "lab/README.md", "lab/check.py", "lab/solutions.md"] if rel == HANDBOOK else REQUIRED):
        if not (les / f).exists(): fail(f"{rel}: missing {f}")
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="vc_")); d = tmp / "lab"
    shutil.copytree(les / "lab", d, ignore=IGN)
    env = dict(os.environ, PYTHONPATH=str(d / "src"))  # stands in for "pip install -e ." of the lab
    r = subprocess.run([sys.executable, "check.py"], cwd=d, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    m = re.findall(r"(\d+)\s*/\s*(\d+)", r.stdout)
    got = tuple(map(int, m[-1])) if m else None
    exp = EXPECTED.get(rel)
    ok = r.returncode != 0 and got == exp
    print(("ok  " if ok else "FAIL"), rel, "starter", got, "expected", exp)
    if not ok: bad.append(rel)
    shutil.rmtree(tmp, ignore_errors=True)


# each lab runs in its own temporary folder, so a few can run side by side
with concurrent.futures.ThreadPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as pool:
    list(pool.map(check_lesson, lessons))

# relative links


def anchors(md):
    """The #names GitHub gives to the headings of a file."""
    text = re.sub(r"```.*?```", "", md.read_text(encoding="utf-8", errors="replace"), flags=re.S)
    names = set(re.findall(r"<a (?:id|name)=\"([^\"]+)\"", text))
    for h in re.findall(r"^#{1,6} +(.+?) *$", text, re.M):
        h = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", h).lower()
        name = re.sub(r"[^\w\- ]", "", h).replace(" ", "-")
        n = 0
        while (name if n == 0 else f"{name}-{n}") in names:
            n += 1
        names.add(name if n == 0 else f"{name}-{n}")
    return names


link = re.compile(r"\[[^\]]*\]\(([^)#\s]*)(#[^)\s]*)?\)")
for md in ROOT.rglob("*.md"):
    if any(p in (".git", "work", ".venv", ".pytest_cache") for p in md.parts) or md.parts[-3:-1] == ("study", "src"): continue  # src: links fit the built page
    text = re.sub(r"```.*?```|`[^`\n]*`", "", md.read_text(encoding="utf-8", errors="replace"), flags=re.S)  # code is not links
    for t, name in link.findall(text):
        if re.match(r"[a-z]+:", t): continue
        goal = md.parent / t if t else md
        if not goal.exists(): fail(f"broken link {md.relative_to(ROOT)} -> {t}")
        elif name and goal.suffix == ".md" and name[1:] not in anchors(goal): fail(f"no such heading {md.relative_to(ROOT)} -> {t}{name}")

# secrets
pat = re.compile(r"(sk-[A-Za-z0-9]{16,}|AKIA[0-9A-Z]{12,}|ghp_[A-Za-z0-9]{20,}|BEGIN (RSA|OPENSSH|PRIVATE))")
for f in ROOT.rglob("*"):
    if f.is_dir() or any(p in (".git", "work", ".venv") for p in f.parts) or f.suffix in (".pyc", ".png"): continue
    for line in f.read_text(encoding="utf-8", errors="ignore").splitlines():
        if pat.search(line) and "FAKE" not in line.upper(): fail(f"key-like string in {f.relative_to(ROOT)}: {line[:60]}")

print(f"\n{len(lessons)} lessons checked; {len(bad)} problem(s)")
sys.exit(1 if bad else 0)
