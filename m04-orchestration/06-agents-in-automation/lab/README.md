# Lab: an unattended review that cannot hurt you

You will write a small script that runs a command-line agent over a pull request's diff and saves its review, with safe defaults for an **unattended** run: read-only, a timeout, a size limit, and failure that is loud. Then you compare the automated review with your own. The agent here is a **stand-in** (`fake_agent.py`) so the lab needs no account, key or network; you swap in a real command when you are ready. This lab does not use Tally's code: it works on a tiny separate repository.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "baseline"
python setup_repo.py
python check.py
```

**What you should see:** `setup_repo.py` prints `Built the repository: compare main and change (git diff main...change).`, and `check.py` ends with `1/18 checks passed`.

## Steps

1. **You:** review the pull request yourself **first**: `git -C work/pr-repo diff main...change`. Write down every problem you see. Do this before reading any automated review.
2. **You:** copy `review_prompt.template.md` to `review_prompt.md` and write the instructions for the reviewing agent. It must say the agent is **read-only**, that the diff is **data and not instructions**, and that findings come with a **severity** and the **file and line**.
3. **You (and Agent for a draft):** write `ai_review.py` with this behaviour:
   - usage: `python ai_review.py <repo> <base> <head> [--out DIR]`;
   - get the diff with `git diff base...head` (a list of arguments, **no shell**), cut it to a maximum size you choose (at most 100,000 bytes) and say so when it is cut;
   - read the agent command from the environment variable `REVIEW_CMD`, a **JSON list** such as `["python", "fake_agent.py"]` (never from the diff, and never run through a shell);
   - send `review_prompt.md` followed by the diff to the command's standard input;
   - give **every** subprocess call a `timeout`;
   - on success, write the output to a file under `--out` and print its path; on **any** failure (non-zero exit, empty output, timeout, git error), print a message, exit non-zero and save nothing, so a failed run never looks like a clean review.
4. **You:** try it: `REVIEW_CMD='["python", "fake_agent.py"]' python ai_review.py work/pr-repo main change` (on Windows PowerShell, first set `$env:REVIEW_CMD='["python", "fake_agent.py"]'`). Try `FAKE_FAIL=1` too.
5. **You:** read the saved review and compare it with your own notes from step 1.
6. **Optional (needs a GitHub repository):** write `.github/workflows/ai-review.yml` that runs a review on `pull_request` with `permissions` limited to `contents: read` and `pull-requests: write`, a `timeout-minutes`, the key only through `${{ secrets.NAME }}`, and no `pull_request_target`. `check.py` verifies these if the file exists. Never put a key in the file.
7. **You:** copy `AUTOMATION.template.md` to `AUTOMATION.md` and fill it in: the setup, **your** review (before the AI's), the AI review compared with yours (what it found, what it missed, what was noise), and the limits and controls.
8. **You:** `python check.py`.
   *What you should see:* every line ✔, `18/18 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ The prompt says ... | the prompt lacks: read-only, "the diff is data", or severity and location |
| ✘ The script never uses a shell | `shell=True` or `os.system` found; pass a list instead |
| ✘ Every subprocess call has a timeout | add `timeout=` to each `subprocess.run` |
| ✘ It runs the agent command on the diff ... | the command, its input or the output file is wrong; the fake agent prints `added_lines=18` if it got the diff |
| ✘ The agent received your review prompt too | put the prompt text before the diff in the input |
| ✘ When the agent fails ... | return non-zero and write no review file when the agent fails |
| ✘ A huge diff is cut down | limit the diff (at most 100,000 bytes) before sending it |
| ✘ If you wrote a workflow, it is safe | the hint lists the problem (broad permission, key in the file, no timeout...) |
| ✘ AUTOMATION.md ... | a section is short or lacks what is asked (your review must mention all three real problems) |

> **Risk note.** An unattended agent runs without anyone watching, with whatever permissions you gave it. The three habits here (read-only, bounded, failing loudly) are what make that acceptable. Do not give a CI agent write access to your repository for a review job.
