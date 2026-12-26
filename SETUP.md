# Setup

This course needs real files, git, a terminal and an agent. Notebooks in the browser do not fit, so there are two ways:

| | You need | Good for | Mind |
|---|---|---|---|
| **1. Your own computer** | Python 3.11 or newer, git | everything, also offline | |
| **2. Codespace** | a GitHub account | a complete workplace in the browser, and a wall between the agent and your own files | the free allowance; your agent needs its own login there |

## 1. Your own computer

```bash
git clone https://github.com/NirajTarway/agentic-engineering
cd agentic-engineering
python facilitator/readiness.py
```

**You should see** a list with a line for each thing the labs need. The script installs nothing and changes nothing.

Then your first check:

```bash
cd m04-introduction/01-what-agentic-engineering-is/lab
python check.py
```

**You should see** red lines and `1/13 checks passed`. That is right: the labs start red on purpose.

**Work in your own copy of a lab.** Many labs begin with `git init`, and that should not happen inside the course's own repository:

```bash
mkdir ~/labs
cp -r . ~/labs/m04-01
cd ~/labs/m04-01
```

An agent is needed from M03 on. M03-01 helps you to choose; no lab depends on a particular one, and most work without an account if you play the agent's part yourself.

## 2. Codespace

On the [repository's page](https://github.com/NirajTarway/agentic-engineering): **Code → Codespaces → Create codespace on main**. After a few minutes you have VS Code in the browser, with Python 3.13, git, pytest, ruff and mypy.

- A personal GitHub account has a free monthly allowance; look up the current one in GitHub's settings under *Billing*. Stop the Codespace when you finish (**Code → Codespaces → ... → Stop**).
- Install your agent there and log in, as on any new computer. Do not put a key into a file of the project.
- Make your lab copies outside the course folder there, too.
- It is a good place for the labs on sandboxes (M06-04) and attacks (M08-01): the agent cannot see your own computer.

## When something does not work

| You see | Try |
|---|---|
| `python` is not found (Windows) | `py check.py`; or install Python from python.org and tick "Add to PATH" |
| `python` is not found (macOS, Linux) | `python3 check.py` |
| activating `.venv` is forbidden (PowerShell) | `Set-ExecutionPolicy -Scope Process RemoteSigned`, for this window only |
| `No module named pytest` | is the environment active? Your prompt should begin with `(.venv)`; then `pip install -r requirements.txt` |
| `Author identity unknown` from git | `git config --global user.name "..."` and `user.email "..."`; GitHub offers a private address for this |
| strange signs instead of ticks (Windows) | `$env:PYTHONUTF8 = "1"` in PowerShell, then again |
| the score is lower than in the lab's text | install `pytest`, `ruff` and `mypy`: some checks count them |
| git says "dubious ownership" | the folder belongs to another user: make your own copy |

Still stuck? Write down what you did, what you expected and what you saw: that is also the best message for your agent. Or open an [issue](https://github.com/NirajTarway/agentic-engineering/issues) with these three lines (and never with a key in it).

Next: [the learning map](study/README.md).
