# Lab: scaffold a project and get it a clean bill of health

`doctor.py` is a 20-point health check for a modern Python project (layout, metadata, tests, types, lint, Git, secrets, agent instructions). You will read what it says about a messy project, see what a healthy one looks like, then **start your own small project with an agent and make it pass**.

## Setup

```bash
uv venv
uv pip install -r requirements.txt      # pytest, ruff, mypy: doctor.py uses them
# fallback: python -m venv .venv ; activate ; pip install -r requirements.txt
source .venv/bin/activate              # Windows PowerShell: .venv\Scripts\Activate.ps1
python check.py                         # at the start: 3/8
```

## Steps

1. **You:** run `python doctor.py samples/messy`. It scores `0/20`. Read every ✘ and its hint. Then open the files in `samples/messy/` and find each problem yourself.
2. **You:** run `python doctor.py samples/good`. It scores `19/20`: only the Git item fails, because the sample is not its own Git repository. Open `samples/good/` and look at how each item is satisfied: `pyproject.toml`, `AGENTS.md`, the tests.
3. **You: write the spec first** (five lines in your notes): what your tool does (a small command-line tool of your own choice, such as counting lines, converting units, or renaming files), its inputs and outputs, and three examples with expected results. No network, no secrets.
4. **Agent (optional):** ask an agent to scaffold the project in a new folder `my_project/` (inside the lab folder). Give it your spec **and the rules of the course**: src layout, `pyproject.toml` only, full type hints, pytest, ruff and mypy configured, `.gitignore`, `AGENTS.md`, a `README.md`, a `LICENSE`. Tell it to run the tests and show you the output. **You:** read everything. (No agent? Copy `samples/good` to `my_project/` and replace the code with yours; change every name.)
5. **You:** `cd my_project`, `git init -b main`, set a *local* identity (`git config user.name "..."`, `git config user.email "..."`; a throwaway one is fine), check `git status`, and commit in at least two steps with specific messages.
6. **You:** from the lab folder run `python doctor.py my_project`. Read the ✘ items. Fix them yourself or ask the agent *one item at a time*, then read each diff.
7. **You:** `uv pip install -e my_project` (or `pip install -e my_project`) and run your command from another folder.
8. **You:** copy `HEALTH.template.md` to `HEALTH.md` and answer both sections.
9. **You:** run `python check.py`.

**What you should see:** `8/8 checks passed`. At the start it shows `3/8`.

## If the check fails

| ✘ | Likely cause |
|---|---|
| doctor.py is the original | you edited it. Restore it; copy it under another name for experiments |
| messy / good sample scores | the samples were changed, or a tool (ruff, mypy, pytest) is not installed in the environment you run `check.py` from |
| my_project exists | the folder must be `lab/my_project`, with `pyproject.toml` directly inside |
| doctor scores my_project at least 18/20 | run `python doctor.py my_project` and read the ✘ lines |
| the two critical items | tests failing, or something key-like (`sk-...`) or an un-ignored `.env` in the folder |
| my_project is your own project | it has under 15 lines of code in `src/`, or still mentions `goodtool` |
| HEALTH.md | the score must appear as `NN/20` in the first section |
