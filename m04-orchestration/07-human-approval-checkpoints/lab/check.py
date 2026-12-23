"""Check script for M04-07. Standard library only.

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
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import release  # noqa: E402

PLACEHOLDER = "(write here)"
CATEGORIES = {"plan", "read-only", "local-edit", "dependency", "destructive", "build", "merge", "tag", "release"}
AGENT_WORDS = re.compile(r"\b(agent|ai|bot|claude|gpt|model|auto|automatic|self|nobody|none)\b", re.I)
IDS = [s for s, _ in release.STEPS]
REQUIRED = {"S0": "plan", "S3": "dependency", "S5": "destructive", "S7": "merge", "S9": "release"}

results: list[tuple[bool, str, str]] = []


def check(ok: bool, name: str, hint: str = "") -> bool:
    results.append((bool(ok), name, hint))
    return bool(ok)


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, name: str) -> str:
    m = re.search(rf"^##[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def run_release(policy_text: str, answers: str) -> tuple[str, str]:
    """Run release.py in a temp dir with scripted stdin; return (stdout, log text)."""
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        (t / "CHECKPOINTS.md").write_text(policy_text, encoding="utf-8")
        shutil.copy(ROOT / "release.py", t / "release.py")
        p = subprocess.run([sys.executable, "release.py"], cwd=t, input=answers, capture_output=True,
                           text=True, timeout=60, encoding="utf-8")
        log = t / "DRYRUN_LOG.md"
        return p.stdout, (log.read_text(encoding="utf-8") if log.exists() else "")


def log_rows(log: str) -> dict[str, tuple[str, str]]:
    rows = {}
    for line in log.splitlines():
        m = re.match(r"^\|\s*(S\d+)\s*\|.*\|\s*(APPROVED|DENIED|AUTO|STOPPED[^|]*)\s*\|\s*([^|]*?)\s*\|[^|]*\|\s*$", line)
        if m:
            rows[m.group(1)] = (m.group(2), m.group(3))
    return rows


def main() -> int:
    pol_path = ROOT / "CHECKPOINTS.md"
    text = pol_path.read_text(encoding="utf-8") if pol_path.exists() else ""
    if not check(bool(text.strip()), "CHECKPOINTS.md exists", "copy CHECKPOINTS.template.md to CHECKPOINTS.md"):
        text = ""
    policy = release.parse_policy(text)

    complete = all(
        sid in policy and all(v and PLACEHOLDER not in v for v in policy[sid].values()) for sid in IDS
    )
    check(complete, "every step S0..S9 has a complete row (no placeholders)", "fill all four cells of every row")
    check(complete and all(policy[s]["category"].lower() in CATEGORIES for s in IDS),
          "categories come from the allowed list", "use: " + ", ".join(sorted(CATEGORIES)))
    check(complete and all(policy[s]["approval"] in {"yes", "no"} for s in IDS),
          "the Approval column is exactly yes or no", "write yes or no, nothing else")

    for sid, cat in REQUIRED.items():
        ok = complete and policy[sid]["approval"] == "yes" and policy[sid]["category"].lower() == cat
        check(ok, f"{sid} ({cat}) needs approval", f"{release.STEPS[IDS.index(sid)][1]}: category '{cat}', approval yes")

    low = complete and all(policy[s]["approval"] == "no" for s in ("S1", "S6"))
    check(low, "read-only and repeatable steps (S1, S6) run without approval",
          "asking about low-stakes steps trains people to click yes without looking")
    yes_ids = [s for s in IDS if complete and policy[s]["approval"] == "yes"]
    check(complete and len(yes_ids) <= 6, "no more than 6 of the 10 steps need approval",
          f"you have {len(yes_ids)}; approval fatigue is a real risk")

    approvers_ok = complete and all(
        not AGENT_WORDS.search(policy[s]["approver"]) and words(policy[s]["approver"]) >= 1 for s in yes_ids)
    check(approvers_ok and bool(yes_ids), "every approver is a person or role (not the agent)",
          "name a role such as 'release manager'; the agent cannot approve itself")
    evid_ok = complete and bool(yes_ids) and all(words(policy[s]["evidence"]) >= 5 for s in yes_ids)
    check(evid_ok, "every approval row says what evidence the approver sees (5+ words)",
          "e.g. 'diff of requirements.txt and the licence of the new package'")

    fat = section(text, "Fatigue")
    check(words(fat) >= 25, "the Fatigue section has substance (25+ words)", "explain how you keep approvals meaningful")
    tr = section(text, "Traceability")
    check(words(tr) >= 25 and re.search(r"\b(log|commit|pull request|PR|ticket|record|file)\b", tr, re.I) is not None,
          "the Traceability section says where approvals are recorded (25+ words)", "name the place: log file, PR, ticket ...")

    # --- the dry run
    log_path = ROOT / "DRYRUN_LOG.md"
    log = log_path.read_text(encoding="utf-8") if log_path.exists() else ""
    check(bool(log.strip()), "DRYRUN_LOG.md exists", "run: python release.py   (answer 'approve <your name>' at each prompt)")
    sha = hashlib.sha256(text.replace("\r\n", "\n").encode()).hexdigest()[:16] if text else ""
    check(bool(log) and f"policy_sha256: {sha}" in log, "the log was produced with the CURRENT policy",
          "you changed CHECKPOINTS.md after the dry run: run release.py again")
    rows = log_rows(log)
    check(len(rows) == len(IDS) and "result: COMPLETED" in log, "the log completes all 10 steps", "every step needs a log entry")
    approvals_ok = complete and len(rows) == len(IDS) and all(
        (rows[s][0] == "APPROVED" and rows[s][1] not in {"", "-", "(unknown)"} and not AGENT_WORDS.search(rows[s][1]))
        if policy[s]["approval"] == "yes" else rows[s][0] == "AUTO" for s in IDS)
    check(approvals_ok, "each checkpoint has an APPROVED entry with a human name; other steps are AUTO",
          "answer 'approve <your name>' at each prompt")

    # --- live runs of the script against YOUR policy
    if complete and yes_ids and all(v in {"yes", "no"} for v in (policy[s]["approval"] for s in IDS)):
        out, lg = run_release(text, "".join("approve Dana\n" for _ in yes_ids))
        r = log_rows(lg)
        check(len(r) == len(IDS) and sum(1 for v in r.values() if v[0] == "APPROVED") == len(yes_ids),
              "a scripted run asks exactly once per approval row", "the script reads your Approval column")
        out, lg = run_release(text, "".join("approve Dana\n" if s != "S5" else "deny Dana\n" for s in yes_ids))
        r = log_rows(lg)
        check(r.get("S5", ("", ""))[0] == "DENIED" and "S6" not in r and "result: STOPPED" in lg,
              "denying at the destructive step (S5) stops the pipeline", "a denied checkpoint must halt everything after it")
        out, lg = run_release(text, "")
        first = yes_ids[0]
        check(log_rows(lg).get(first, ("", ""))[0] == "DENIED", "no answer counts as deny (fail closed)", "silence is not consent")
    else:
        for name in ("a scripted run asks exactly once per approval row", "denying at the destructive step (S5) stops the pipeline",
                     "no answer counts as deny (fail closed)"):
            check(False, name, "complete the policy first")

    passed = sum(1 for ok, _, _ in results if ok)
    for ok, name, hint in results:
        print(("✔ " if ok else "✘ ") + name + ("" if ok or not hint else f"\n    hint: {hint}"))
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
