# Solutions: M10-01

A reference. Do yours first: other solutions pass too, and the documents must be your own. With these files the check prints `12/12 checks passed`.

## Reference `deploy.py`

````python
"""Install a build next to the old one, check it, switch, and go back.

    python deploy.py builds/1.0.0      python deploy.py --rollback      python deploy.py --status
"""
import json
import os
import shutil
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path


def current(root):
    """Given: the live version, or None."""
    pointer = Path(root) / "current"
    return pointer.read_text(encoding="utf-8").strip() if pointer.exists() else None


def install(build, root):
    build, target = Path(build), Path(root) / "releases" / Path(build).name
    if target.exists():
        raise FileExistsError(f"{target.name} is already installed; a changed build needs a new version")
    shutil.copytree(build, target, ignore=shutil.ignore_patterns("__pycache__"))
    return target.name


def healthy(release, env, seconds=5):
    release = Path(release).resolve()
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    process = subprocess.Popen([sys.executable, "app.py"], cwd=release, env={**env, "PORT": str(port)},
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        deadline = time.monotonic() + seconds
        while time.monotonic() < deadline:
            if process.poll() is not None:
                return False, f"stopped with exit code {process.returncode}"
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{port}/readyz", timeout=1) as reply:
                    version = json.loads(reply.read()).get("version")
                return (True, "ok") if version == release.name else (False, f"reports version {version}")
            except (urllib.error.URLError, OSError, ValueError):  # not listening yet, or 503
                time.sleep(0.1)
        return False, f"not ready after {seconds} seconds"
    finally:
        process.terminate()
        try:
            process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()


def switch(root, version, action):
    root = Path(root)
    new = root / "current.new"
    new.write_text(version + "\n", encoding="utf-8")
    os.replace(new, root / "current")  # a reader sees the old text or the new text, never half of it
    with (root / "history.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps({"action": action, "version": version}) + "\n")


def deploy(build, root, env, seconds=5):
    version = install(build, root)
    ok, reason = healthy(Path(root) / "releases" / version, env, seconds)
    if ok:
        switch(root, version, "deploy")
    return {"ok": ok, "version": version, "reason": reason}


def rollback(root):
    history = Path(root) / "history.jsonl"
    live = []  # deployments that still count; a rollback takes the last one off
    for line in history.read_text(encoding="utf-8").splitlines() if history.exists() else []:
        step = json.loads(line)
        if step["action"] == "deploy":
            live.append(step["version"])
        else:
            live.pop()
    if len(live) < 2:
        return None
    switch(root, live[-2], "rollback")
    return live[-2]


def main(args, root="live"):
    if args == ["--status"]:
        print("live version:", current(root) or "none")
    elif args == ["--rollback"]:
        version = rollback(root)
        print(f"rolled back to {version}" if version else "nothing to go back to")
        return 0 if version else 1
    elif len(args) == 1 and Path(args[0]).is_dir():
        try:
            result = deploy(args[0], root, dict(os.environ))
        except FileExistsError as e:
            print(f"nothing done: {e}")
            return 1
        print(f"{result['version']}: {'live' if result['ok'] else 'refused, ' + result['reason']}; live version: {current(root) or 'none'}")
        return 0 if result["ok"] else 1
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
````

## Reference `DEPLOY.md`

````markdown
# How we deploy tally-deploy

## Who approves
The maintainer on duty decides. They first read the change list and the new settings of the release, then the output of the deployment script. The agent that wrote the change does not count as an approver.

## What is checked
The script proves that the build starts with our settings, becomes ready, and really is the version we asked for. It does not prove that the answers are right: that is the job of the tests before the build, and of the signals we watch after the switch.

## How to go back
Run `python deploy.py --rollback`. Anyone on duty may do this at once, without asking, and explains it afterwards. We last tried it on the day this file was written, with builds 1.0.0 and 1.1.0.

## What the agent may not do
It may not deploy to the real folder: its account can only write to its own work folder. It has no real key: the pipeline sets TALLY_KEY when it starts the service. It may not delete or change an installed version.
````

## Exercise notes

1. `1.2.0`: readiness (503 until the time was over). `1.3.0`: the exit code. `1.4.0`: the version. "The process runs" would have let `1.2.0` and `1.4.0` through.
2. The files of `1.2.0` are already installed from step 5, and an installed version is never overwritten. In a fresh folder with `TALLY_REGION` set, `1.2.0` becomes ready and goes live, so the code was fine and the release was incomplete. A useful line: "New or changed settings: name, example value, who sets it in production."
3. The smoke test catches a build that starts, reports the right version and computes nonsense. Keep it to one or two questions: it guards the switch and does not replace the tests.
4. With `1.0.0, 1.1.0, 1.5.0` live in that order and `keep=3`, nothing may go. The live version and the previous one on the list of deployments are always protected, whatever their age. Refused builds are good candidates.
5. The build job stores its files as an artifact, and both deploy jobs download that same artifact. The production job uses an environment with required reviewers. Unless you ran it, say that the approval and the secrets are unproven.

**Challenge.** Watching in silence is the hard part, and it is what finds the missing step.

## Self-check answers

1. Deploying puts the files in place; releasing lets users reach them.
2. Otherwise old or wrongly numbered software passes as the new one.
3. A version must always mean the same files, or nobody knows what is running.
4. The old version is still installed, so only a pointer changes.
5. Production credentials, and the right to approve its own work.
