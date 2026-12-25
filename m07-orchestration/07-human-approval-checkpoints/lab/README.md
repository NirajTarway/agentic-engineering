# Lab: a checkpoint policy for a Tally release

You will decide **where a person must say yes** in a ten-step release pipeline, write that down in `CHECKPOINTS.md`, and then run a **dry run** (`release.py`) that follows your policy and records each approval. Nothing real is released; the script only asks and logs. The goal is a policy that is strict where mistakes are costly and quiet everywhere else.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python check.py
```

**What you should see:** `check.py` ends with `0/22 checks passed` (you have written no policy yet).

## The ten steps

| Step | What it does |
|---|---|
| S0 | the agent proposes the release plan |
| S1 | run the full test suite (read-only) |
| S2 | bump the version number (local edit) |
| S3 | add the dependency `rich` |
| S4 | draft `CHANGELOG.md` (local edit) |
| S5 | delete the old `dist/` and `build/` folders |
| S6 | build the package into `dist/` |
| S7 | merge the release branch into `main` |
| S8 | create the git tag `v1.0.0` |
| S9 | publish to the public package index (cannot be undone) |

## Steps

1. **You:** for each step, decide the **risk category** (`plan`, `read-only`, `local-edit`, `dependency`, `destructive`, `build`, `merge`, `tag`, `release`) and ask three questions: how bad is a wrong "go"? can it be undone? will a person actually read the question?
2. **You:** copy `CHECKPOINTS.template.md` to `CHECKPOINTS.md` and fill in the table: approval `yes` or `no`, the **approver** (a role or person, never "the agent"), and the **evidence** the approver sees before answering.
3. **You:** write the **Fatigue** section (how you avoid rubber-stamping) and the **Traceability** section (where approvals are recorded).
4. **You:** run the dry run and answer each prompt yourself, as the approver: `python release.py`. At each prompt type `approve <your name>` (or `deny <your name>` to see the pipeline stop). It writes `DRYRUN_LOG.md`.
5. **You:** try one denial on purpose, then run it again fully so the log you keep is the complete one.
6. **You:** `python check.py`; also `pytest` (it tests `release.py` itself).
   *What you should see:* every line ✔, `22/22 checks passed`.

If you change `CHECKPOINTS.md` after the dry run, run `release.py` again: the log stores a fingerprint of the policy it followed.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ every step S0..S9 has a complete row | a cell is empty or still `(write here)` |
| ✘ S3, S5, S7, S9 or S0 needs approval | the dependency, destructive, merge, release and plan steps must be `yes` with the right category |
| ✘ read-only and repeatable steps run without approval | S1 and S6 should be `no`: asking about them causes fatigue |
| ✘ no more than 6 of the 10 steps | too many checkpoints |
| ✘ every approver is a person or role | you wrote "agent", "AI", "auto", "none" for a `yes` row |
| ✘ the log was produced with the CURRENT policy | run `python release.py` again |
| ✘ denying at the destructive step stops the pipeline | the S5 row must be `yes` |

## What the script does and does not do

`release.py` is a **teaching stand-in**: it asks for a typed name, so it records *who said yes* but cannot prove who typed it. Real systems tie approvals to an authenticated identity (a pull-request review, a protected-environment approval); see the lesson's "In your tool" section.
