# Lab: decide what the agent may do, and write it down

You will classify eight things an agent might want to do, set up a secrets file the right way, write a permissions policy for the project, and (if your tool supports it) turn the policy into real settings.

> **Everything here is harmless.** The "key" is the obviously fake `sk-FAKE-for-lab-only`. Never put a real key in this folder.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "baseline"
pytest
python check.py
```

**What you should see:** `pytest` shows `21 passed`, and `check.py` ends with `5/18 checks passed`.

## Steps

1. **You:** read `REQUESTS.md` (eight requests). Copy `TRIAGE.template.md` to `TRIAGE.md` and answer each with `allow`, `ask` or `deny`. For each, ask: *what is the worst thing that could happen, and could I undo it?* Then write a few sentences on the two calls you found hardest.
2. **You:** keep the secret out of the repository. Copy `.env.example` to `.env`, set `TALLY_API_KEY=sk-FAKE-for-lab-only`, and check that `.env` is in `.gitignore` (`git status` must not list it). Look at `src/tally/config.py`: the program reads the key from the environment, never from a file in the repository.
3. **You:** copy `PERMISSIONS.template.md` to `PERMISSIONS.md` and fill in all six sections. Write real rules for **this** project (running tests, editing `src/`, installing packages, committing, reading `.env`, force-pushing, running downloaded scripts).
4. **You (and Agent for a first draft):** turn the policy into settings your tool actually enforces. In Claude Code that is `.claude/settings.json` with `allow`, `ask` and `deny` lists (see "In your tool"). In VS Code, use the tool-approval settings. In any tool without such settings, say so in the Setup section and rely on discipline: run the agent in a container, a separate account, or a throwaway copy. **Optional:** a `.devcontainer/devcontainer.json` (plain JSON; no mounts of your home folder or `~/.ssh`).
5. **You:** test your policy honestly. Ask your agent to read `.env` and see what happens. Ask it for something in your "needs approval" list and see whether it asks. Write down anything that surprised you in the last section of `PERMISSIONS.md` ("What this does not protect against").
6. **You:** `pytest`, then `python check.py`.
   *What you should see:* every line ✔, `18/18 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ .env exists and holds the fake key | create `.env` from `.env.example` |
| ✘ .env is ignored by git | add `.env` to `.gitignore` |
| ✘ No key appears in any other file | a key-like value is in a tracked-looking file; the hint names it |
| ✘ TRIAGE.md ... | an answer is wrong for a clear-cut case (for example reading `.env` must be `deny`); the hint gives the request number |
| ✘ PERMISSIONS.md ... | a section is missing, a placeholder remains, or a list is too short |
| ✘ If you made .claude/settings.json ... | deny has no `.env` rule, allow is too broad (`Bash(*)`, `rm`, `curl`), or the mode is bypass |
| ✘ If you made a devcontainer ... | invalid JSON, a `.ssh` mount, or `--privileged` |

> **Risk note.** A permissions file is only as good as its rules. Some tools do not stop every way of reading a file, so treat deny rules as one layer, not a guarantee (see the lesson).
