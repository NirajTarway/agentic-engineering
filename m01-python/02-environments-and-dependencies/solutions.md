# Solutions: M01-02

## Lab: the expected state

After step 6 with uv, `pyproject.toml` contains:

```toml
dependencies = [
    "tallyfmt",
]
...
[tool.uv.workspace]
members = ["packages/tallyfmt-2.0"]

[tool.uv.sources]
tallyfmt = { workspace = true }
```

(uv 0.14.0 treats a local folder with its own `pyproject.toml` as a workspace member. Other uv versions may write it differently. The check script only needs `tallyfmt` in the dependencies and version 2 in the environment.) The pip fallback is `dependencies = ["tallyfmt>=2"]` plus `requirements.txt` lines `./packages/tallyfmt-2.0`, `-e .`, `pytest>=8`.

Tested: `uv venv`, `uv pip install ./packages/tallyfmt-1.0 -e . pytest`, the `AttributeError`, `uv add ./packages/tallyfmt-2.0` (output `- tallyfmt==1.0.0`, `+ tallyfmt==2.0.0`), a fresh-clone `uv sync` and `uv run pytest -q` (`1 passed`), and the same end state built with `python -m venv` and `pip`. Both pass `python check.py` 14/14.

## Reference `ENV_NOTES.md`

> **Which interpreter.** `C:\...\lab\.venv\Scripts\python.exe`. It lives inside the project folder, so this project has its own Python and its own packages.
>
> **Why not global.** If every project installs into the one global Python, two projects that need different versions of the same library conflict, and an install for one project can silently break another. A per-project environment isolates them and makes the setup reproducible on another machine.
>
> **What I installed and why.** pytest for the tests, tally in editable mode, and tallyfmt 2.0.0, because tally calls `tallyfmt.money()`, which only exists from version 2.

## Exercise answers

1. `.venv/pyvenv.cfg`; `.venv/Scripts/python.exe` (or `.venv/bin/python`); `.venv/Lib/site-packages` (or `.venv/lib/python3.x/site-packages`).
2. `uv sync` (or `python -m venv .venv` and the install again). The environment is disposable; what is valuable is `pyproject.toml` and the lock file. If deleting `.venv` breaks the project, something is undeclared.
3. Without the venv, `sys.prefix` is the global installation; with `.venv/.../python` it is the `.venv` folder. Same code, different interpreter, different `site-packages`.
4. Typical differences: the agent activates a venv or uses `uv sync` (good), suggests `pip install tallyfmt` from the internet (wrong here: the library is local), or omits the lock step. Mark each as safe or legacy.
5. Look for: a long history, several releases, a known maintainer, a repository link that matches. Be wary of a package with one recent release and no repository, or a name that is one letter from a famous package. There is no single right answer; the habit is to *look first*. M08-03 treats look-alike packages in depth.

## Self-check

1. A project-local folder (usually `.venv`) with its own Python link and its own installed packages.
2. It lists everything installed, direct and transitive, so you cannot tell what you actually asked for.
3. The exact version of every package, so every machine builds the identical environment.
4. A fresh clone: build the environment from the files alone and run the tests.
5. A package name on the public index can be claimed by anyone; a plausible-sounding name may be a look-alike or malicious. Check before you add.
