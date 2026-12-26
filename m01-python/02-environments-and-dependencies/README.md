# M01-02 Environments and dependencies

| | |
|---|---|
| **Objectives** | explain what a virtual environment is and why every project gets its own; create one with uv (and with `venv` + `pip`); declare, install and lock a dependency; reproduce a project on a "new laptop"; check what an agent installed |
| **Prerequisites** | [M01-01](../01-python-essentials/README.md) (or the skip-test). Python 3.11+ and a terminal |
| **Time** | about 90 minutes |
| **Tools** | Python 3.11+, [uv](https://docs.astral.sh/uv/) (tested here with uv 0.14.0; a fallback with `venv` + `pip` is given). An agent is optional |

## Why it matters

"It works on my machine" is the oldest bug in software, and agents make it worse: an agent happily runs `pip install` for whatever it thinks it needs, into whatever Python it finds. Next week nothing runs, nobody knows why, and nobody can rebuild the setup. A project needs its **own** Python environment, a **written** list of what it depends on, and a **recorded** set of exact versions. You can then rebuild it anywhere, and you can *see* what an agent changed.

## Intuition

Think of a workshop. If all projects share one toolbox, a tool borrowed for one job disappears for another, and nobody knows which version of the drill is in there. A **virtual environment** is a toolbox per project. The **dependency list** is the note on the lid saying what must be inside. The **lock file** is the packing slip with exact makes and models.

### The picture

The project file says what you want, the lock file says exactly what you got, and the environment can always be rebuilt.

```mermaid
flowchart LR
  P["pyproject.toml: what we need"] --> L["Lock file: exact versions"]
  L --> E1["Your environment"]
  L --> E2["Your colleague's environment"]
  L --> E3["CI"]
  E1 -.->|"broken? delete and rebuild"| L
```

## Concepts

**Virtual environment ("venv").** A folder (conventionally `.venv`) inside your project that holds a link to a Python interpreter and its own `site-packages` folder, where installed libraries go. Programs run with `.venv`'s Python see only what is installed there. It is not a copy of Python and not a container. It is cheap and disposable: delete it and make it again.

**Package and dependency.** A *package* is a library someone published (on PyPI, the public index). A *dependency* is a package your project needs. *Direct* dependencies are the ones you name; *transitive* ones are what those need in turn.

**Declaring a dependency.** The project's `pyproject.toml` lists direct dependencies under `[project] dependencies`, with version rules such as `"requests>=2.31"`. This is the file a human (and an agent) reads to know what the project needs. (A bare `requirements.txt` is the older way; it stays here only as a pip fallback.)

**Lock file.** A generated file (`uv.lock`) recording the *exact* version of every direct and transitive dependency. The same lock gives the same environment on every machine. You commit it. You never edit it by hand.

**uv.** One fast tool that creates environments, adds and removes dependencies, writes the lock file, runs commands inside the environment, installs Python versions and builds packages. It is open source and free. It replaces a pile of older tools, but it makes standard things (`.venv`, `pyproject.toml`), so nothing you learn here locks you in.

| I want to... | uv | standard tools (the fallback) |
|---|---|---|
| make an environment | `uv venv` | `python -m venv .venv` |
| install packages into it | `uv pip install NAME` | `.venv/bin/python -m pip install NAME` (this needs an environment made with `python -m venv`: `uv venv` does not put `pip` in it) |
| add a dependency to the project | `uv add NAME` (installs, edits `pyproject.toml`, updates `uv.lock`) | edit `pyproject.toml` by hand, then `pip install -e .` |
| rebuild from the files (a "new laptop") | `uv sync` | `python -m venv .venv`, then `pip install -r requirements.txt` |
| run a command in the environment | `uv run pytest` | activate the venv, then `pytest` |

(On Windows the interpreter is `.venv\Scripts\python`; on macOS and Linux it is `.venv/bin/python`.)

**Activation.** `source .venv/bin/activate` (Windows: `.venv\Scripts\Activate.ps1`) just puts `.venv`'s Python first on your `PATH`. You never *need* it: calling `.venv/bin/python` directly, or `uv run`, works the same. Know it, because tutorials and agents use it.

**Never install into the global Python.** One shared global environment is how conflicts, broken tools and "which version is this?" start. Install in the project's `.venv`, always.

**Where does a name come from?** `uv add requests` downloads whatever is called `requests` on PyPI. Anyone can publish a package under an unused name, so an agent that "helpfully" adds a package with a plausible name may add something you never meant. Check names. (M08-03 covers look-alike packages. In this lab the library comes from a local folder, which also avoids the problem.)

## Walkthrough (an example; agent output varies from run to run)

Priya's colleague hands her a Tally project: "just run it".

> **You:** `python -m tally 1250` → `ModuleNotFoundError: No module named 'tallyfmt'`

> **Prompt (You → Agent):** Tally needs a library called tallyfmt. Fix it.

> **Example agent output:** "Run `pip install tallyfmt`."

Priya stops. Three things are wrong with this answer, and she can see them because of this lesson. It installs into whichever Python is current (the global one, probably). It changes nothing in the project, so the colleague's next clone breaks the same way. And she has not checked what `tallyfmt` *is*. She asks again, this time with constraints:

> **Prompt:** Use this project's own `.venv`. Declare the dependency in pyproject.toml so a fresh clone works. Tell me the exact commands and what each changes. Don't install anything into the global Python.

She **reads** the commands before running them, runs them, and then does the test that matters: copy the project to a new folder *without* `.venv`, run `uv sync`, and run the tests. If that works, the setup is reproducible. If it does not, the declaration is incomplete, whatever the agent said.

## In your tool

uv is a command-line program, so this works the same in Claude Code, Cursor, VS Code or a plain terminal. Ask the agent to *show* commands first; you run them.

| | |
|---|---|
| Install uv | `pip install uv` (works anywhere Python does), `pipx install uv`, or a package manager. uv's own installer is a script you download and run: that is **running code from the internet**, so read it first, or prefer the options above. The official options are on the [uv installation page](https://docs.astral.sh/uv/getting-started/installation/) (that page was not re-read for this lesson). |
| Check | `uv --version`. This lesson's commands were run with **uv 0.14.0 on Windows**. They were **not** run on macOS or Linux; the commands are the same, only paths differ. |
| Agent permissions | keep "ask before running commands" on while an agent installs anything (M03-01) |

Checked on 2026-12-25 against the [uv documentation](https://docs.astral.sh/uv/) landing page (commands `uv venv`, `uv init`, `uv add`, `uv run`, `uv lock`, `uv sync`) and by running them. `uv pip install` is not on that landing page; it was run and works as shown here.

## Spot the legacy

| Legacy | Why it is a problem | Modern |
|---|---|---|
| `pip install x` into the global Python | pollutes a shared environment; nobody can reproduce it | `uv add x` (without uv: `.venv/bin/python -m pip install x` in an environment made with `python -m venv`) |
| `pip freeze > requirements.txt` as the only record | mixes direct and transitive packages, so nobody knows what you *chose* | declare direct dependencies in `pyproject.toml`; let a lock file hold the exact versions |
| `sudo pip install` | installs system-wide with admin rights: worse, and can break the operating system's own tools | never |
| `virtualenv`, `pipenv`, `conda` mixed in one project | several tools, several state files | one tool per project |

## Common mistakes

- **Running the agent's `pip install` without looking where it goes.** Always check `which python` / `Get-Command python` first.
- **Committing `.venv`.** It is large, machine-specific and rebuildable. Put `.venv/` in `.gitignore`.
- **Declaring nothing.** "It's installed in my venv" is not a declaration. A fresh clone is the test.
- **Editing `uv.lock` by hand.** Regenerate it with `uv lock`.
- **A loose version rule everywhere** (`"requests"`). Today's release may break you tomorrow. State the minimum you tested with (`>=2.31`) and let the lock fix the exact version.

<details>
<summary>Optional deep dive: what is inside a .venv?</summary>

Open `.venv` after creating one. `pyvenv.cfg` says which Python it came from. `Scripts/` (Windows) or `bin/` (macOS, Linux) holds `python`, and also `pip` when the environment was made with `python -m venv` (`uv venv` leaves it out, because `uv pip` does that job). `Lib/site-packages` (or `lib/python3.x/site-packages`) holds installed packages. When you run `.venv/bin/python`, Python sees the `pyvenv.cfg` next to it and adds that `site-packages` to its search path instead of the global one. That is the whole trick.
</details>

## Summary

- One environment per project; never install into the global Python.
- Declare direct dependencies in `pyproject.toml`; commit a lock file for the exact versions.
- The test of a setup is a fresh clone: `uv sync`, run the tests.
- Read the commands an agent proposes, check where they install, and check the names it adds.

## Lab

[`lab/`](lab/README.md): a Tally that needs a newer library than the one "installed". You reproduce the failure, fix it properly, and prove it with a fresh-clone test. Then [exercises](exercises.md) and [solutions](solutions.md).

## Further reading

- [uv documentation](https://docs.astral.sh/uv/) (official, free).
- [`venv`: creation of virtual environments](https://docs.python.org/3/library/venv.html) (official).
- [Installing packages](https://packaging.python.org/en/latest/tutorials/installing-packages/) (Python Packaging User Guide).
- [Managing dependencies in `pyproject.toml`](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/) (Python Packaging User Guide).

**See also:** AI Odyssey [Setting up your environment](https://github.com/NirajTarway/ai-odyssey/tree/main/00-foundations/00-python/01-setup) is the gentler first version; this lesson is the project-level one with `uv`.

Previous: [M01-01 Python essentials](../01-python-essentials/README.md) · Module: [M01](../README.md) · Next: [M01-03 A modern project](../03-a-modern-project/README.md)

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M01](../../study/interview/m01.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->
