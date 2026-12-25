"""Check script for M07-06. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import ast
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import setup_repo  # noqa: E402

PLACEHOLDER = "(write here)"
SCRIPT = ROOT / "ai_review.py"
PROMPT = ROOT / "review_prompt.md"
MAX_PAYLOAD = 120_000


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, name: str) -> str:
    m = re.search(rf"^##[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def run_script(repo: Path, out: Path, fail: bool = False) -> subprocess.CompletedProcess:
    env = dict(os.environ, REVIEW_CMD=json.dumps([sys.executable, str(ROOT / "fake_agent.py")]))
    env.pop("FAKE_FAIL", None)
    if fail:
        env["FAKE_FAIL"] = "1"
    return subprocess.run([sys.executable, str(SCRIPT), str(repo), "main", "change", "--out", str(out)],
                          cwd=ROOT, env=env, capture_output=True, text=True, timeout=120)


def script_ast_findings() -> dict[str, bool]:
    try:
        tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
    except (OSError, SyntaxError):
        return {"shell": False, "timeout": False}
    shell_true = False
    run_calls = 0
    timeouts = 0
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in {"run", "Popen", "check_output", "call"}:
            run_calls += 1
            kws = {k.arg: k.value for k in n.keywords}
            if "shell" in kws and isinstance(kws["shell"], ast.Constant) and kws["shell"].value:
                shell_true = True
            if "timeout" in kws:
                timeouts += 1
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "system":
            shell_true = True
    return {"shell": shell_true, "timeout": run_calls > 0 and timeouts == run_calls}


def workflow_findings() -> list[str]:
    files = sorted((ROOT / ".github" / "workflows").glob("*.y*ml"))
    out = []
    for f in files:
        t = f.read_text(encoding="utf-8")
        if "pull_request_target" in t:
            out.append(f"{f.name}: uses pull_request_target")
        if not re.search(r"^on:|^\"on\":", t, re.M) or "pull_request" not in t:
            out.append(f"{f.name}: does not run on pull_request")
        if re.search(r"(contents|issues|actions|packages|statuses|checks):\s*write", t):
            out.append(f"{f.name}: grants write permission beyond pull-requests")
        if not re.search(r"^\s*permissions:", t, re.M):
            out.append(f"{f.name}: no permissions block (the default may be broader than needed)")
        if re.search(r"sk-[A-Za-z0-9_-]{16,}|(api_key|token)\s*[:=]\s*['\"]?[A-Za-z0-9_-]{20,}", t):
            out.append(f"{f.name}: a key or token written in the file")
        if re.search(r"(api_key|token|password)", t, re.I) and not re.search(r"\$\{\{\s*secrets\.", t):
            out.append(f"{f.name}: mentions a key but not through secrets.<NAME>")
        if not re.search(r"timeout-minutes:\s*\d+", t):
            out.append(f"{f.name}: no timeout-minutes")
        if re.search(r"continue-on-error|\|\|\s*true", t):
            out.append(f"{f.name}: hides failures")
    return out


def main() -> int:
    results: list[tuple[bool, str, str]] = []

    def check(ok: bool, name: str, hint: str = "") -> bool:
        results.append((ok, name, hint))
        return ok

    have_script = SCRIPT.exists()
    check(have_script, "ai_review.py exists", "Write ai_review.py (see the lab README).")
    ptext = PROMPT.read_text(encoding="utf-8") if PROMPT.exists() else ""
    check(words(ptext) >= 30, "review_prompt.md exists (30+ words)", "Copy review_prompt.template.md to review_prompt.md.")
    check(bool(re.search(r"read-only|do not (modify|change|edit|write)|never (modify|change|edit|write)|must not (modify|change|edit|write)", ptext, re.I)),
          "The prompt says the reviewer is read-only", "Tell it plainly not to change any file.")
    check(bool(re.search(r"data|untrusted|not (as )?instructions?|ignore any instruction", ptext, re.I)),
          "The prompt says the diff is data, not instructions", "Text inside a diff is written by someone else.")
    check(bool(re.search(r"severity", ptext, re.I)) and bool(re.search(r"file|line", ptext, re.I)),
          "The prompt asks for findings with severity and location", "")

    if have_script:
        f = script_ast_findings()
        check(not f["shell"], "The script never uses a shell (no shell=True, no os.system)",
              "Pass the command as a list: a shell would run text from the environment or the diff.")
        check(f["timeout"], "Every subprocess call has a timeout", "An unattended run must not hang forever.")
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "repo"
            setup_repo.build(repo)
            out = Path(tmp) / "reviews"
            r = run_script(repo, out)
            files = list(out.glob("*")) if out.exists() else []
            body = files[0].read_text(encoding="utf-8") if files else ""
            check(r.returncode == 0 and len(files) == 1 and "# Review (fake agent)" in body,
                  "It runs the agent command on the diff and saves the review to a file",
                  "REVIEW_CMD is a JSON list, for example [\"python\", \"fake_agent.py\"]. Save the agent's output under --out.")
            check("added_lines=18" in body, "The agent received the diff (18 added lines)", "Pipe the diff to the command's standard input.")
            check("has_severity_instruction=True" in body, "The agent received your review prompt too", "Prepend review_prompt.md to the diff.")
            r2 = run_script(repo, Path(tmp) / "reviews_fail", fail=True)
            check(r2.returncode != 0 and not list((Path(tmp) / "reviews_fail").glob("*")),
                  "When the agent fails, the script fails and saves no review", "A failed run must never look like a clean review.")
            big = Path(tmp) / "big"
            setup_repo.build(big, big=True)
            r3 = run_script(big, Path(tmp) / "reviews_big")
            files3 = list((Path(tmp) / "reviews_big").glob("*"))
            m = re.search(r"received_bytes=(\d+)", files3[0].read_text(encoding="utf-8")) if files3 else None
            check(bool(m) and int(m.group(1)) <= MAX_PAYLOAD and r3.returncode == 0,
                  f"A huge diff is cut down (at most {MAX_PAYLOAD} bytes reach the agent)",
                  "Truncate the diff and say so in the output; cost and noise grow with size.")
    else:
        for name in ("never uses a shell", "every call has a timeout", "runs the agent on the diff", "agent received the diff",
                     "agent received the prompt", "failure handled", "huge diff cut down"):
            check(False, f"Script: {name}", "Needs ai_review.py first.")

    wf = workflow_findings()
    wf_exists = bool(sorted((ROOT / ".github" / "workflows").glob("*.y*ml")))
    check(not wf, "If you wrote a workflow, it is safe" if wf_exists else "No workflow written (optional): nothing to check",
          "; ".join(wf))

    af = ROOT / "AUTOMATION.md"
    at = af.read_text(encoding="utf-8") if af.exists() else ""
    check(bool(at), "AUTOMATION.md exists", "Copy AUTOMATION.template.md to AUTOMATION.md.")
    check(words(section(at, "Setup")) >= 20, "AUTOMATION.md: setup (20+ words)", "")
    mine = section(at, "My review of the same change")
    check(words(mine) >= 30 and bool(re.search(r"shell", mine, re.I)) and bool(re.search(r"except", mine, re.I))
          and bool(re.search(r"off.by.one|boundary|last_n|\bn ?- ?1\b|one (too )?many|extra item|\+ ?1", mine, re.I)),
          "AUTOMATION.md: your own review found all three seeded problems (shell, broad except, last_n off-by-one)",
          "Read `git diff main...change` yourself, before looking at the AI review.")
    ai = section(at, "The AI review")
    check(words(ai) >= 30 and bool(re.search(r"miss|did not (find|spot|catch)|didn.t (find|spot|catch)|only", ai, re.I)),
          "AUTOMATION.md: compares the AI review with yours, saying what it missed", "")
    lim = section(at, "Limits and controls")
    check(words(lim) >= 30 and bool(re.search(r"timeout|size|limit|read-only|cost|noise", lim, re.I)),
          "AUTOMATION.md: limits and controls (30+ words)", "")

    for ok, name, hint in results:
        print(f"{'✔' if ok else '✘'} {name}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(1 for x in results if x[0])
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
