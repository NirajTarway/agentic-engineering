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
    raise NotImplementedError("copy to root/releases/<version>; FileExistsError if it is there already")


def healthy(release, env, seconds=5):
    raise NotImplementedError("start it on a free port, wait for the right version, always stop it: (ok, reason)")


def switch(root, version, action):
    raise NotImplementedError("replace root/current in one step; add a line to root/history.jsonl")


def deploy(build, root, env, seconds=5):
    raise NotImplementedError("install, check, switch; on failure the old version stays live")


def rollback(root):
    raise NotImplementedError("the version that was live before the current one was deployed, or None")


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
