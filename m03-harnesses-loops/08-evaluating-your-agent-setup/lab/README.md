# Lab: a small benchmark for your own agent setup

You will compare two setups of your agent on the same six small tasks, measure what happened, and write down what you can and cannot conclude. `bench.py` prepares fresh workspaces and measures results. **It never calls an agent**: you (or your editor's agent) do the work in each workspace.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "baseline"
python bench.py list
python check.py
```

**What you should see:** a list of six tasks, and `check.py` ends with `0/7 checks passed`.

> **Important.** The hidden checks live in `tasks/`. When you run an agent, **open only the workspace folder** (`runs/<label>/<task>/`) in your editor, never the lab folder. An agent that can read `tasks/` can read the answers, and your comparison would measure nothing.

## Steps

1. **You:** decide the **one thing** you will change between setups A and B. Good candidates: an `AGENTS.md` with a few rules versus none; asking for a plan first versus not; a different model; a "run the tests" instruction versus none. Change **one** thing, so you can say what caused a difference. Pick two short labels (say `plain` and `rules`).
2. **You:** for setup A, for each of the six tasks:
   ```bash
   python bench.py start plain t1_negative_format --note "no instruction file at all"
   ```
   It creates a fresh copy of the code in `runs/plain/t1_negative_format/` and prints the task. Work **in that folder** with your agent, set up as setup A says (so, for `rules`, put your `AGENTS.md` into the workspace first). Count your attempts (each time you re-prompt the agent about the same task counts as one).
3. **You:** when done:
   ```bash
   python bench.py finish plain t1_negative_format --attempts 2
   ```
   It runs the hidden check and the original tests, notes whether you edited the original tests (that counts as a fail), measures the minutes, and records the result in `results/plain.jsonl`.
4. **You:** repeat for all tasks (at least four of the six are needed), then do the same for setup B with a different label. Use the same tasks for both.
5. **You:** `python bench.py compare plain rules` to see the table.
6. **You:** copy `EVAL.template.md` to `EVAL.md` and fill it in. The most important section is **How sure am I?**: one run of six tasks proves little, so say what else could explain the difference.
7. **You:** `python check.py`.
   *What you should see:* every line ✔, `9/9 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ At least two result files / share at least 4 tasks | run the same four or more tasks for each of two labels |
| ✘ Recorded results match the workspaces | `check.py` re-runs the checks on `runs/`; the workspace changed after `finish`, or a result file was edited. Run `finish` again |
| ✘ Each label has a note | start each label with `--note "what is different"`, and make the notes differ |
| ✘ EVAL.md ... both pass counts | quote the counts from `compare`, written like `5/6` |
| ✘ honest about uncertainty | at least 40 words that mention noise, few runs, or other differences |

Each `start` refuses to overwrite an existing workspace. To redo a run, use a new label, or delete that one workspace folder yourself, by its exact path.

> **Cost note.** Running an agent six times costs time, and possibly money, depending on your tool and plan. Start with four tasks if you prefer; the check accepts four.
