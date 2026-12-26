# Lab: tally-deploy, five builds and one way back

`builds/` holds five versions of a very small web service. Two are good, three are bad in different ways. You and your agent write `deploy.py`, which installs a build next to the old one, starts it on a spare port, and switches only if it proves itself. Real processes are started and stopped on your own computer; nothing leaves it, and the "secret" is fake.

## Setup

Python 3.11 or newer; nothing to install (`requirements.txt` is empty on purpose). Work in your own copy of this folder.

```bash
python check.py
```

**What you should see:** the untouched starter ends with `0/12 checks passed`. That is intended.

## Steps

1. **You:** read one `builds/*/app.py`. What does `/readyz` answer, and what does the service need in order to be ready? Do **not** compare the five versions yet: your script should find the bad ones.
2. **You:** read the behaviour below and write down one question you would ask before building it. Then hand the task to your agent.
3. **Agent (you review):** implement `deploy.py`. `current` and the command line are given.
   - `install(build, root)`: copy the folder to `root/releases/<version>`, where the version is the folder's name; return the version. If that version exists already, raise `FileExistsError` and change nothing.
   - `healthy(release, env, seconds=5)`: start `app.py` from the release folder with the given environment plus `PORT` (a free port). Ask `http://127.0.0.1:<port>/readyz` again and again. Return `(True, "ok")` when it answers 200 **and** reports the release's version. Otherwise return `(False, reason)`: `stopped with exit code N`, `reports version X`, or `not ready after N seconds`. Always stop the process and wait for it, also after an error.
   - `switch(root, version, action)`: write the version to `root/current` so that a reader never sees half a file (write a temporary file, then `os.replace`), and append one JSON line `{"action", "version"}` to `root/history.jsonl`.
   - `deploy(build, root, env, seconds=5)`: install, check, switch with action `deploy`. Return `{"ok", "version", "reason"}`. If the check fails, `current` stays as it is.
   - `rollback(root)`: go to the version that was live before the current one was deployed, with action `rollback`; return it. If there is none, return `None` and change nothing. A second rollback must not return to the version you just left.
4. **You:** review the diff. Look for: a process that stays alive after an error, `shell=True`, a deleted old version, a secret in a message.
5. **You:** try it. Set the fake secret first: in bash `export TALLY_KEY=sk-FAKE-for-lab-only`, in PowerShell `$env:TALLY_KEY = "sk-FAKE-for-lab-only"`. Then run, one line at a time:

   ```text
   python deploy.py builds/1.0.0
   python deploy.py builds/1.1.0
   python deploy.py builds/1.2.0
   python deploy.py --status
   python deploy.py --rollback
   ```

   *What you should see:* two versions go live, `1.2.0` is refused with a reason, and the rollback ends at `1.0.0`. The folder `live/` holds the result; it is ignored by git.
6. **You:** copy `DEPLOY.template.md` to `DEPLOY.md` and fill it in. These are your decisions, not the agent's.
7. **You:** `python check.py`.

   *What you should see:* every line ✔, `12/12 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ install ... refuses to overwrite | raise `FileExistsError` before copying |
| ✘ the wrong version is refused | compare the `version` in the answer with the folder's name |
| ✘ every process was stopped | use `try: ... finally:` around the whole check, then `terminate()` and `wait()`; start it with `subprocess.Popen` |
| ✘ rollback ... | a rollback removes the last deployment from the list of steps; it does not add a new one to return to |
| ✘ DEPLOY.md ... | a section is short, or "How to go back" lacks the command |

## Honest limits

One computer, one copy of the service, no users. The lab shows the order of the steps and the way back. It does not show traffic shifting, several machines or a database that changes with the release (that is [M10-02](../../02-releases-you-can-undo/README.md)).
