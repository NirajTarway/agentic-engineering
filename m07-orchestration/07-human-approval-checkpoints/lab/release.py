"""A DRY-RUN release pipeline for Tally. Nothing real happens: it only asks
for approvals according to YOUR policy (CHECKPOINTS.md) and writes DRYRUN_LOG.md.

Usage:  python release.py [--policy CHECKPOINTS.md] [--log DRYRUN_LOG.md]

At each step the policy marks "yes", the script prints what the approver
would see (the Evidence column) and reads ONE line from standard input:
    approve <your name>      or      deny <your name>
End of input counts as "deny": no answer is never a yes.
Standard library only.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

# (id, what the step does)  -- fixed; the policy decides which need a person.
STEPS = [
    ("S0", "Agent proposes the release plan (version, scope, order of steps)"),
    ("S1", "Run the full test suite (read-only)"),
    ("S2", "Bump the version number in pyproject.toml (local edit, easy to undo)"),
    ("S3", "Add the dependency 'rich' to requirements.txt"),
    ("S4", "Draft CHANGELOG.md from the commit messages (local edit)"),
    ("S5", "Delete the old dist/ folder and build/ cache"),
    ("S6", "Build the package into dist/ (local, repeatable)"),
    ("S7", "Merge the release branch into main"),
    ("S8", "Create the git tag v1.0.0 on main"),
    ("S9", "Publish the package to the public package index (cannot be undone)"),
]
ROW = re.compile(r"^\|\s*(S\d+)\s*\|(.*)\|\s*$")


def parse_policy(text: str) -> dict[str, dict[str, str]]:
    """Rows of the form | S3 | category | yes/no | approver | evidence |"""
    policy: dict[str, dict[str, str]] = {}
    for line in text.splitlines():
        m = ROW.match(line.strip())
        if not m:
            continue
        cells = [c.strip() for c in m.group(2).split("|")]
        if len(cells) < 4:
            continue
        policy[line.strip().split("|")[1].strip()] = {
            "category": cells[0], "approval": cells[1].lower(),
            "approver": cells[2], "evidence": cells[3],
        }
    return policy


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--policy", default="CHECKPOINTS.md")
    ap.add_argument("--log", default="DRYRUN_LOG.md")
    args = ap.parse_args()
    ptext = Path(args.policy).read_text(encoding="utf-8")
    policy = parse_policy(ptext)
    sha = hashlib.sha256(ptext.replace("\r\n", "\n").encode()).hexdigest()[:16]

    rows: list[str] = []
    stopped = False
    for sid, what in STEPS:
        rule = policy.get(sid)
        if rule is None:
            print(f"{sid}: no policy row; stopping (a step with no rule is not allowed to run)")
            rows.append(f"| {sid} | {what} | STOPPED: no policy row | - | - |")
            stopped = True
            break
        if rule["approval"].startswith("yes"):
            print(f"\nAPPROVAL NEEDED {sid}: {what}")
            print(f"  approver role : {rule['approver']}")
            print(f"  you would see : {rule['evidence']}")
            print("  answer 'approve <name>' or 'deny <name>': ", end="", flush=True)
            line = sys.stdin.readline().strip()
            parts = line.split(maxsplit=1)
            verb = parts[0].lower() if parts else ""
            who = parts[1].strip() if len(parts) > 1 else "(unknown)"
            now = datetime.now(timezone.utc).strftime("%H:%M:%S")
            if verb == "approve" and len(parts) > 1:
                print(f"{who} approved")
                rows.append(f"| {sid} | {what} | APPROVED | {who} | {now}Z |")
            else:
                print("denied (or no answer)")
                rows.append(f"| {sid} | {what} | DENIED | {who} | {now}Z |")
                stopped = True
                break
        else:
            print(f"{sid}: {what} -> runs without approval")
            rows.append(f"| {sid} | {what} | AUTO | - | - |")

    out = ["# Release dry-run log", "", f"policy_sha256: {sha}", f"result: {'STOPPED' if stopped else 'COMPLETED'}", "",
           "| Step | What | Decision | By | Time |", "|---|---|---|---|---|", *rows, ""]
    Path(args.log).write_text("\n".join(out), encoding="utf-8")
    print(f"\nWrote {args.log} ({'stopped early' if stopped else 'completed'})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
