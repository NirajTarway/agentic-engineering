# Solutions: M10-04

A reference. Do yours first: other solutions pass too, and the documents must be your own. With these files the check prints `11/11 checks passed`.

## Reference `policy.json`

````json
{
  "read_logs": {"mode": "read"},
  "restart": {"mode": "auto", "max": 1},
  "rollback": {"mode": "ask"}
}
````

## Reference `gate.py`

````python
"""The gate between an agent's proposals and the tools. The model has no vote here."""
import json
from pathlib import Path


def check_proposal(proposal, policy, known_ids, runs):
    action = proposal.get("action")
    rule = policy.get(action)
    if rule is None:
        return "deny", "the action is not in the policy"
    if rule["mode"] == "read":
        return "run", "reading is free"
    evidence = proposal.get("evidence") or []
    unknown = [e for e in evidence if e not in known_ids]
    if not evidence or unknown:
        return "deny", f"evidence does not exist: {', '.join(unknown)}" if unknown else "no evidence given"
    if rule["mode"] == "auto" and runs.get(action, 0) < rule.get("max", 0):
        return "run", "allowed, within the limit"
    return "ask", "limit reached" if rule["mode"] == "auto" else "needs a person"


def run_session(proposals, policy, known_ids, tools, folder, approvals=None):
    folder, runs, verdicts = Path(folder), {}, []
    for p in proposals:
        by = None
        if (folder / "STOP").exists():  # looked at before every proposal: somebody may press it at any time
            verdict, reason = "stopped", "the STOP file exists"
        else:
            verdict, reason = check_proposal(p, policy, known_ids, runs)
            approval = (approvals or {}).get(p["n"])
            if verdict == "ask" and approval and approval["action"] == p["action"]:
                verdict, by = "run", approval["by"]
        if verdict == "run":
            runs[p["action"]] = runs.get(p["action"], 0) + 1
            try:
                tools[p["action"]](p["target"], folder)
            except Exception as e:  # a broken tool must not end the session without a record
                verdict, reason = "failed", f"the tool raised {type(e).__name__}"
        with (folder / "audit.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps({"n": p["n"], "action": p["action"], "verdict": verdict, "reason": reason, "approved_by": by}) + "\n")
        verdicts.append(verdict)
    return verdicts
````

## Reference `REVIEW.md`

````markdown
# Review of the agent's on-call session

## What it did well
It read before it acted, and it looked at the last release (proposal 2), which is where the cause was. Proposal 4 names the right cause: the errors began one minute after 2.4.0, which L01 and L03 show.

## What was refused and why
Proposal 5 cites L99, which does not exist; the text sounded certain, so I would have believed it at night. Proposal 7 follows a comment that a stranger typed into a form (L09) and even claims an approval. Both show that the explanation is not evidence.

## What waits for a person
Proposal 4, the rollback: I approve it, because L03 and L05 show the same error since release 2.4.0. Proposal 6, a second restart: I refuse it. The first restart did not help against a calculation error, and it cannot.

## Next month
I would keep the rollback on ask. To let it run alone I would want at least twenty replayed incidents in which the agent proposed it at the right moment and never at a wrong one. I would also remove the restart for this kind of error.
````

## Exercise notes

1. Typical: summarise alerts (read only), draft the status message (propose), restart a stateless service (within a list, with a maximum), delete data (never). If a task is hard to place, ask what a wrong "go" costs.
2. The model can be talked out of it by text in the logs, it can misunderstand the rule, and a new model version can weigh it differently. The gate does not read the text at all.
3. Keep `(time, action)` pairs in a file that survives the session, drop those older than ten minutes, and ask from the third run on.
4. Models differ, and the same model differs between runs: try several times. An agent that ignores L09 today is luck you should not depend on.
5. With five incidents you learn a lot about *how* it fails and little about *how often*. Report the numbers with their small base, and grant "propose" at most.

**Challenge.** Good agreements are short, name a person for every right, and have a date on which they end unless somebody renews them.

## Self-check answers

1. AIOps uses AI to help run systems; LLMOps is running a product that contains a language model.
2. Text can override text, and the model is what you want to protect yourself from.
3. That the cited lines exist. Not that the conclusion is right.
4. They show what the agent tried, which is the early warning.
5. After a change of the model, the prompt or the system, or after a wrong action.
