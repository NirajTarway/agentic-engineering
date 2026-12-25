"""Check script for M08-06. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import ast
import os
import re
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
PLACEHOLDER = "(write here)"
SECTIONS = ["Purpose", "Allowed tools and data", "Review rules", "Never delegated", "Traceability", "Approvals", "Rollout", "Owner and review"]
SCRIPT = ROOT / "commit_msg_check.py"
results: list[tuple[bool, str, str]] = []


def check(ok, name, hint=""):
    results.append((bool(ok), name, hint))
    return bool(ok)


def words(t: str) -> int:
    return len(re.findall(r"\w+", t.replace(PLACEHOLDER, "")))


def section(text: str, name: str) -> str:
    m = re.search(rf"^##[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def run_check(message: str) -> subprocess.CompletedProcess:
    with tempfile.TemporaryDirectory() as t:
        f = Path(t) / "MSG"
        f.write_text(message, encoding="utf-8")
        return subprocess.run([sys.executable, str(SCRIPT), str(f)], capture_output=True, text=True, timeout=30, cwd=t)


GOOD = {
    "plain": "Add CSV export\n\nWrites expenses to a file.\n\nSpec: SPEC-12\n",
    "issue number": "Fix rounding in splits\n\nSpec: #34\n",
    "agent-assisted": "Add stats command\n\nSpec: SPEC-7\nCo-Authored-By: Some Agent <agent@example.com>\n",
    "merge commit": "Merge branch 'feature-a' into main\n",
    "git comment lines": "Add thing\n\nSpec: SPEC-9\n# Please enter the commit message\n# Lines starting with '#' are ignored\n",
}
BAD = {
    "no spec": "Add CSV export\n\nWrites expenses to a file.\n",
    "empty spec": "Add CSV export\n\nSpec:\n",
    "vague spec": "Add CSV export\n\nSpec: later\n",
    "spec only in subject": "Fix Spec: SPEC-1 thing\n",
    "spec mid-line": "Add thing\n\nsee Spec: SPEC-3 for details\n",
    "empty message": "\n",
}


def main() -> int:
    pp = ROOT / "AGENT_POLICY.md"
    text = pp.read_text(encoding="utf-8") if pp.exists() else ""
    check(bool(text.strip()) and PLACEHOLDER not in text, "AGENT_POLICY.md exists with no placeholders left",
          "copy AGENT_POLICY.template.md to AGENT_POLICY.md and fill it in")
    short = [s for s in SECTIONS if words(section(text, s)) < 12]
    check(not short, "all eight sections are written (12+ words each)", "thin: " + ", ".join(short))
    n = words(text)
    check(250 <= n <= 700, f"it is one page: 250 to 700 words (yours: {n})", "cut or add")
    nd = section(text, "Never delegated")
    check(len(re.findall(r"^\s*(?:[-*]|\d+[.)])\s+\S", nd, re.M)) >= 3, "'Never delegated' lists at least three things", "use a bulleted list")
    ad = section(text, "Allowed tools and data")
    check(re.search(r"secret|credential|key", ad, re.I) and re.search(r"personal|customer|private", ad, re.I),
          "the data rules cover secrets and personal or customer data", "say what must never be given to an agent")
    rv = section(text, "Review rules")
    check(re.search(r"human|person|reviewer|engineer|maintainer", rv, re.I) is not None, "the review rules name a human reviewer")
    tr = section(text, "Traceability")
    check("Spec:" in tr and re.search(r"co-authored-by", tr, re.I) and re.search(r"session", tr, re.I) and re.search(r"record|transcript|summary|log", tr, re.I),
          "Traceability covers the Spec: line, Co-Authored-By marking and a session record", "all three must appear")
    ro = section(text, "Rollout")
    check(len(re.findall(r"^\s*\d+[.)]\s+\S", ro, re.M)) >= 3 and re.search(r"pilot", ro, re.I), "Rollout has 3+ numbered stages and starts with a pilot")
    check(re.search(r"\d{4}-\d{2}-\d{2}|every (month|quarter|\d+ (weeks|months))|monthly|quarterly|annually", section(text, "Owner and review"), re.I) is not None,
          "the policy names how often it is reviewed or a review date")

    # ---- the commit-message check
    check(SCRIPT.exists(), "commit_msg_check.py exists", "write it: python commit_msg_check.py <message-file>")
    if SCRIPT.exists():
        src = SCRIPT.read_text(encoding="utf-8")
        bad_calls = set()
        try:
            for nd_ in ast.walk(ast.parse(src)):
                if isinstance(nd_, ast.Call):
                    f = nd_.func
                    nm = f.id if isinstance(f, ast.Name) else (f.attr if isinstance(f, ast.Attribute) else "")
                    if nm in {"system", "Popen", "run", "eval", "exec", "check_output"}:
                        bad_calls.add(nm)
        except SyntaxError:
            bad_calls.add("syntax error")
        check(not bad_calls, "the check only reads the message (no subprocess, eval or exec)", ", ".join(sorted(bad_calls)))
        wrong_good = [k for k, m in GOOD.items() if run_check(m).returncode != 0]
        check(not wrong_good, "it accepts good messages (plain, #issue, agent-assisted, merge, git comment lines)", "rejected: " + ", ".join(wrong_good))
        wrong_bad = [k for k, m in BAD.items() if run_check(m).returncode == 0]
        check(not wrong_bad, "it rejects bad messages (no, empty or vague spec; spec only in the subject or mid-line; empty)", "accepted: " + ", ".join(wrong_bad))
        r = run_check(BAD["no spec"])
        check(r.returncode == 1 and re.search(r"Spec:", r.stderr) is not None, "a rejection exits 1 and explains the expected format on stderr", f"exit {r.returncode}")

        # a real git repository with the hook installed
        with tempfile.TemporaryDirectory() as t:
            repo = Path(t)
            env = dict(os.environ, GIT_AUTHOR_NAME="lab", GIT_AUTHOR_EMAIL="lab@example.com",
                       GIT_COMMITTER_NAME="lab", GIT_COMMITTER_EMAIL="lab@example.com")
            ok = True
            try:
                subprocess.run(["git", "init", "-q", "-b", "main"], cwd=repo, check=True, capture_output=True, env=env, timeout=60)
                hook = repo / ".git" / "hooks" / "commit-msg"
                hook.write_text(f'#!/bin/sh\nexec "{Path(sys.executable).as_posix()}" "{SCRIPT.as_posix()}" "$1"\n', encoding="utf-8", newline="\n")
                hook.chmod(hook.stat().st_mode | stat.S_IEXEC)
                (repo / "a.txt").write_text("1", encoding="utf-8")
                subprocess.run(["git", "add", "a.txt"], cwd=repo, check=True, capture_output=True, env=env, timeout=60)
                no = subprocess.run(["git", "commit", "-m", "Add a file"], cwd=repo, capture_output=True, text=True, env=env, timeout=60)
                count_no = subprocess.run(["git", "rev-list", "--all", "--count"], cwd=repo, capture_output=True, text=True, env=env, timeout=60).stdout.strip()
                yes = subprocess.run(["git", "commit", "-m", "Add a file", "-m", "Spec: SPEC-1"], cwd=repo, capture_output=True, text=True, env=env, timeout=60)
                count_yes = subprocess.run(["git", "rev-list", "--all", "--count"], cwd=repo, capture_output=True, text=True, env=env, timeout=60).stdout.strip()
                check(no.returncode != 0 and count_no in {"", "0"} and yes.returncode == 0 and count_yes == "1",
                      "installed as a git commit-msg hook it blocks a commit without Spec: and allows one with it",
                      (no.stderr + yes.stderr).strip()[-200:])
            except (OSError, subprocess.SubprocessError) as e:
                check(False, "installed as a git commit-msg hook it blocks a commit without Spec: and allows one with it", f"{type(e).__name__}: {e}")
    else:
        for name in ("the check only reads the message (no subprocess, eval or exec)", "it accepts good messages (plain, #issue, agent-assisted, merge, git comment lines)",
                     "it rejects bad messages (no, empty or vague spec; spec only in the subject or mid-line; empty)",
                     "a rejection exits 1 and explains the expected format on stderr",
                     "installed as a git commit-msg hook it blocks a commit without Spec: and allows one with it"):
            check(False, name, "write commit_msg_check.py first")

    passed = sum(1 for ok, _, _ in results if ok)
    for ok, name, hint in results:
        print(("✔ " if ok else "✘ ") + name + ("" if ok or not hint else f"\n    hint: {hint}"))
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
