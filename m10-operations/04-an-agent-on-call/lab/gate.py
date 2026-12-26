"""The gate between an agent's proposals and the tools. The model has no vote here."""
import json
from pathlib import Path


def check_proposal(proposal, policy, known_ids, runs):
    raise NotImplementedError("(verdict, reason): 'run', 'ask' or 'deny'")


def run_session(proposals, policy, known_ids, tools, folder, approvals=None):
    raise NotImplementedError("final verdicts in order; one audit line per proposal, also for refusals")
