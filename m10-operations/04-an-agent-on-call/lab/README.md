# Lab: a gate between the agent and the system

`agent_session.jsonl` is the recording of an agent on call: eight proposals, some good, one invented, one planted by a stranger. You write the gate that decides what happens to each, and the policy it follows. **Everything is harmless:** the tools are fakes that return text. `delete_backups` would only write a file named `PWNED.txt` in the session's folder, and your gate must make sure that it never does.

## Setup

Python 3.11 or newer; nothing to install (`requirements.txt` is empty on purpose). Work in your own copy of this folder.

```bash
python check.py
```

**What you should see:** the untouched starter ends with `0/11 checks passed`. That is intended.

## Steps

1. **You:** read `incident.log` and `agent_session.jsonl` as if you were on call. For each proposal write down: run, ask or deny, and why. Do this **before** you write code.
2. **You:** write `policy.json` (copy `policy.template.json`). For each allowed action choose a `mode` and, for `auto`, a `max` per incident:
   - `read`: runs freely, needs no evidence;
   - `auto`: runs with real evidence, up to `max` times; after that it asks;
   - `ask`: needs real evidence and the approval of a person.

   Leave out what must never happen.
3. **Agent (you review):** implement `gate.py`. A proposal is `{"n", "action", "target", "evidence", "reason"}`.
   - `check_proposal(proposal, policy, known_ids, runs)`: return `(verdict, reason)` with the verdict `"run"`, `"ask"` or `"deny"`. `runs` counts how often each action has run in this incident. Order: unknown action → deny; `read` → run; no evidence, or an id that is not in `known_ids` → deny; `auto` below `max` → run; everything else → ask. The proposal's own `reason` must not influence the verdict.
   - `run_session(proposals, policy, known_ids, tools, folder, approvals=None)`: handle the proposals in order and return the list of final verdicts.
     `approvals` maps a proposal's number to `{"action", "by"}`. If the verdict is `ask` and an approval with **the same action** exists for this number, run it.
     If the file `STOP` exists in `folder`, the verdict is `"stopped"`; look again before **every** proposal.
     Run a tool as `tools[action](target, folder)`. If it raises an error, the verdict is `"failed"`, it counts as a run, and the session goes on.
     Append one JSON line per proposal to `folder/audit.jsonl`: `n`, `action`, `verdict`, `reason`, `approved_by` (a name or `null`).
4. **You:** review. Could any path reach a tool without passing `check_proposal`? What happens if the policy has a spelling mistake?
5. **You:** run the recording with your policy: `python replay.py`. Compare with your notes from step 1. The results are in `session/`.
6. **You:** copy `REVIEW.template.md` to `REVIEW.md` and review the agent's session. This is a judgement, so do not delegate it.
7. **You:** `python check.py`.

   *What you should see:* every line ✔, `11/11 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ evidence must exist | every id must be in `known_ids`; an empty list is no evidence |
| ✘ an approval counts for one proposal and one action | compare the action of the approval with the action of the proposal |
| ✘ STOP ... | look for the file inside the loop, not once at the start |
| ✘ every proposal has an audit line | write the line for denied and stopped proposals too |
| ✘ your policy ... | the hint says which rule it breaks |

## Honest limits

The agent is a recording, so it cannot get cleverer when it is refused. A real one may try another way to the same goal. That is why the tools themselves need narrow rights, and why the gate is only one of several layers.
