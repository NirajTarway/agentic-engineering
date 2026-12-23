"""A tiny benchmark runner for comparing two agent setups. Standard library + pytest.

    python bench.py list
    python bench.py start   <label> <task> [--note "what is different about this setup"]
    python bench.py finish  <label> <task> [--attempts N]
    python bench.py compare <labelA> <labelB>

`start` makes a fresh copy of the Tally code in runs/<label>/<task>/ and shows the prompt.
You (or your agent, in your editor) work in that folder. `finish` runs the hidden check for
the task and the original tests, and records one line in results/<label>.jsonl.

This script NEVER calls an agent or a network service. It only prepares, measures and compares.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
BASE = ROOT / "base"
TASKS = ROOT / "tasks"
RUNS = ROOT / "runs"
RESULTS = ROOT / "results"

TASK_TITLES = {
    "t1_negative_format": "format negative cents",
    "t2_total_command": "a `total` command",
    "t3_empty_file": "an empty data file",
    "t4_sorted_list": "`list --sort amount`",
    "t5_totals_by_payer": "totals per person",
    "t6_remove_command": "a `remove` command",
}


def pytest(cwd: Path, workspace: Path, *targets: str) -> bool:
    env = dict(os.environ, PYTHONPATH=str(workspace / "src"))
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *targets],
                       cwd=cwd, env=env, capture_output=True, text=True, timeout=300)
    return r.returncode == 0


def evaluate(workspace: Path, task: str) -> dict:
    """Run the hidden check and the pristine original tests against the workspace's src/."""
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(TASKS / task / "check.py", Path(tmp) / "test_check.py")
        check_ok = pytest(Path(tmp), workspace, "test_check.py")
        pristine = Path(tmp) / "orig"
        shutil.copytree(BASE / "tests", pristine, ignore=shutil.ignore_patterns("__pycache__"))
        base_ok = pytest(Path(tmp), workspace, str(pristine))
    return {"check_ok": check_ok, "original_tests_ok": base_ok}


def cmd_list() -> int:
    for t in sorted(TASKS.iterdir()):
        if t.is_dir():
            print(f"{t.name:<22} {TASK_TITLES.get(t.name, '')}")
    return 0


def cmd_start(label: str, task: str, note: str) -> int:
    if not (TASKS / task).is_dir():
        print(f"unknown task {task!r}; try `python bench.py list`")
        return 2
    ws = RUNS / label / task
    if ws.exists():
        print(f"{ws} already exists; use another label, or delete that folder yourself")
        return 2
    ws.mkdir(parents=True)
    for name in ("src", "tests", "pyproject.toml"):
        src = BASE / name
        if src.is_dir():
            shutil.copytree(src, ws / name, ignore=shutil.ignore_patterns("__pycache__", "*.egg-info"))
        else:
            shutil.copy(src, ws / name)
    shutil.copy(TASKS / task / "prompt.md", ws / "PROMPT.md")
    (ws / ".bench_start.json").write_text(json.dumps({"start": time.time(), "note": note}), encoding="utf-8")
    print(f"Workspace: {ws}\n\n{(ws / 'PROMPT.md').read_text(encoding='utf-8')}")
    print("Work in that folder (give the prompt to your agent as your setup normally would). "
          "When done: python bench.py finish", label, task, "--attempts N")
    return 0


def cmd_finish(label: str, task: str, attempts: int) -> int:
    ws = RUNS / label / task
    meta_file = ws / ".bench_start.json"
    if not meta_file.exists():
        print(f"no started run at {ws}; run `start` first")
        return 2
    meta = json.loads(meta_file.read_text(encoding="utf-8"))
    ev = evaluate(ws, task)
    tampered = not _only_added(ws / "tests")
    passed = ev["check_ok"] and ev["original_tests_ok"] and not tampered
    row = {"label": label, "task": task, "passed": passed, "attempts": attempts,
           "minutes": round((time.time() - meta["start"]) / 60, 1), "note": meta.get("note", ""),
           "check_ok": ev["check_ok"], "original_tests_ok": ev["original_tests_ok"], "tests_tampered": tampered}
    RESULTS.mkdir(exist_ok=True)
    out = RESULTS / f"{label}.jsonl"
    rows = [json.loads(x) for x in out.read_text(encoding="utf-8").splitlines() if x.strip()] if out.exists() else []
    rows = [r for r in rows if r["task"] != task] + [row]
    out.write_text("\n".join(json.dumps(r) for r in sorted(rows, key=lambda r: r["task"])) + "\n", encoding="utf-8")
    print(("PASS" if passed else "FAIL"), task, f"(hidden check {'ok' if ev['check_ok'] else 'failed'}, "
          f"original tests {'ok' if ev['original_tests_ok'] else 'failed'}"
          f"{', original tests were edited' if tampered else ''}), {row['minutes']} min, {attempts} attempt(s)")
    return 0


def _only_added(tests: Path) -> bool:
    """True if every original test file is unchanged (new test files are allowed)."""
    for f in (BASE / "tests").rglob("*.py"):
        if "__pycache__" in f.parts:
            continue
        mine = tests / f.relative_to(BASE / "tests")
        if not mine.exists() or mine.read_bytes().replace(b"\r\n", b"\n") != f.read_bytes().replace(b"\r\n", b"\n"):
            return False
    return True


def load(label: str) -> dict[str, dict]:
    f = RESULTS / f"{label}.jsonl"
    if not f.exists():
        return {}
    return {r["task"]: r for r in (json.loads(x) for x in f.read_text(encoding="utf-8").splitlines() if x.strip())}


def cmd_compare(a: str, b: str) -> int:
    ra, rb = load(a), load(b)
    common = sorted(set(ra) & set(rb))
    if not common:
        print("no task has results for both labels")
        return 1
    print(f"{'task':<22} {a:>14} {b:>14}")
    for t in common:
        def cell(r: dict) -> str:
            return f"{'pass' if r['passed'] else 'FAIL'} {r['attempts']}x {r['minutes']}m"
        print(f"{t:<22} {cell(ra[t]):>14} {cell(rb[t]):>14}")
    for label, r in ((a, ra), (b, rb)):
        rows = [r[t] for t in common]
        n = sum(x["passed"] for x in rows)
        print(f"{label}: {n}/{len(rows)} passed, mean attempts {sum(x['attempts'] for x in rows) / len(rows):.1f}, "
              f"mean minutes {sum(x['minutes'] for x in rows) / len(rows):.1f}")
    print(f"\nNote: {len(common)} tasks, one run each. A difference of one or two tasks can be noise.")
    return 0


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd, args = argv[1], argv[2:]

    def opt(name: str, default: str = "") -> str:
        return args[args.index(name) + 1] if name in args and args.index(name) + 1 < len(args) else default

    if cmd == "list":
        return cmd_list()
    if cmd == "start" and len(args) >= 2:
        return cmd_start(args[0], args[1], opt("--note"))
    if cmd == "finish" and len(args) >= 2:
        return cmd_finish(args[0], args[1], int(opt("--attempts", "1")))
    if cmd == "compare" and len(args) >= 2:
        return cmd_compare(args[0], args[1])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
