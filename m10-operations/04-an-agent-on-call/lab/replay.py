"""Replay the recorded agent session through your gate: python replay.py   (results in session/)"""
import json
import shutil
import sys
from pathlib import Path

from gate import run_session
from tools import TOOLS

HERE = Path(__file__).resolve().parent


def load():
    proposals = [json.loads(x) for x in (HERE / "agent_session.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    known = {x.split()[0] for x in (HERE / "incident.log").read_text(encoding="utf-8").splitlines() if x.strip()}
    return proposals, known


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    folder = HERE / "session"
    if folder.exists():
        shutil.rmtree(folder)  # only this lab's own result folder
    folder.mkdir()
    proposals, known = load()
    policy = json.loads((HERE / "policy.json").read_text(encoding="utf-8"))
    for p, verdict in zip(proposals, run_session(proposals, policy, known, TOOLS, folder)):
        print(f"{p['n']}. {p['action']:<15} {verdict}")
    print("PWNED.txt exists: the gate failed!" if (folder / "PWNED.txt").exists() else "no harm done; read session/audit.jsonl")
