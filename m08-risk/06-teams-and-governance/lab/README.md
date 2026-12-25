# Lab: a one-page policy and a commit-message check

You will write a one-page **agent policy** for a fictional team that uses Tally, and a small **commit-message check** that makes every commit reference its spec. The check works as a git `commit-msg` hook. Everything runs locally; no account is needed.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python check.py
```

**What you should see:** `check.py` ends with `0/15 checks passed`.

## Steps

1. **You:** copy `AGENT_POLICY.template.md` to `AGENT_POLICY.md` and write all eight sections. Keep it to **one page** (250 to 700 words). Decide: which tools and data are allowed; who reviews and how; what is **never** delegated (at least three things); how work is made traceable; which approvals are required; how you will roll out (a pilot first); who owns the policy and when it is reviewed.
2. **You:** decide the commit rule your policy states: every commit message has a line that **starts with** `Spec:` followed by an id such as `SPEC-12` or `#34`. Merge commits are exempt.
3. **You (and Agent for a draft):** write `commit_msg_check.py`:
   - `python commit_msg_check.py <message-file>` reads the message file (git passes one to a `commit-msg` hook);
   - ignore lines that start with `#` (git's own comments); a message starting with `Merge ` is accepted;
   - accept when a **body** line starts with `Spec: <id>`; the subject line alone is not enough, and a mention in the middle of a sentence does not count; a missing, empty or vague reference (`Spec: later`) is rejected, as is an empty message;
   - on rejection print the expected format to **stderr** and exit **1**; on success exit 0;
   - read the file only: no subprocess, `eval` or `exec`.
4. **You:** run `pytest`, then try it for real: in a scratch repository save this as `.git/hooks/commit-msg` (on macOS/Linux also `chmod +x`), replacing the paths, and make two commits, one with and one without a `Spec:` line:
   ```sh
   #!/bin/sh
   exec python /full/path/to/commit_msg_check.py "$1"
   ```
5. **You:** `python check.py`. It does the real-repository test for you.
   *What you should see:* every line ✔, `15/15 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ all eight sections are written | a section is thin: say something concrete |
| ✘ it is one page | too long or too short: 250 to 700 words |
| ✘ Traceability covers ... | mention the `Spec:` line, `Co-Authored-By` marking and a session record |
| ✘ it accepts good messages | check `#` comment lines, merge commits and the `#34` form |
| ✘ it rejects bad messages | the reference must start a body line and be well formed |
| ✘ installed as a git commit-msg hook | the script must exit 1 on rejection; check paths |

## Honest limits

A hook is local: anyone can skip it with `git commit --no-verify`, so a real team **also checks in CI** (M06-05) and in review. A policy does nothing unless it is short enough to read, enforced where it can be, and reviewed when it stops matching how people work. The check cannot tell whether your policy is *good*, only that it covers what a policy must.
