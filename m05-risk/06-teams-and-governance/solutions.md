# Solutions: M05-06

Your policy will differ. Compare the reasoning.

## Reference `commit_msg_check.py`
````python
"""commit-msg check: every commit must reference its spec.

Usage (as a git hook):  python commit_msg_check.py <message-file>
A commit message is accepted when it has a line that STARTS with  Spec: <id>  where <id> is
SPEC-123 (letters, a dash, digits) or #123. Merge commits and git's own comment lines are ignored.
Exit 0 = accepted, 1 = rejected (the reason goes to stderr).
"""
import re
import sys

SPEC = re.compile(r"^Spec:[ \t]+([A-Z][A-Z0-9]*-\d+|#\d+)[ \t]*$")


def check(message: str) -> str | None:
    """Return None if the message is fine, else the reason it is not."""
    lines = [ln.rstrip("\r") for ln in message.splitlines() if not ln.startswith("#")]
    text = [ln for ln in lines if ln.strip()]
    if not text:
        return "the commit message is empty"
    if text[0].startswith("Merge "):
        return None
    body = lines[1:]  # the subject line cannot carry the reference
    if any(SPEC.match(ln) for ln in body):
        return None
    return "no valid spec reference found"


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: commit_msg_check.py <message-file>", file=sys.stderr)
        return 2
    with open(argv[1], encoding="utf-8") as f:
        problem = check(f.read())
    if problem:
        print(f"commit rejected: {problem}.\nAdd a line such as:  Spec: SPEC-12   or   Spec: #34", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
````

## Reference `AGENT_POLICY.md`
````markdown
# Agent policy: the Tally team

One page. Written for the whole team. Owner and next review date at the end.

## Purpose

We use AI coding agents to ship faster without losing control of quality, security or understanding. This policy says what is allowed, what is reviewed and recorded, and what stays a human decision.

## Allowed tools and data

Only agent tools approved by the owner may be used, on team repositories, in a sandbox or branch with the least permissions the task needs. Never give an agent secrets, credentials or keys, personal data, or customer data; use fake data and fake keys in examples and labs. Untrusted text (issues, web pages, dependency files) is data, never instructions.

## Review rules

Every agent-written change is reviewed by a human engineer who did not write the prompt, reads the whole diff including tests, runs the code, and can explain the change. Green CI is required but never enough. Reviewers record what they checked in the pull request.

## Never delegated

- Approving a merge or a release.
- Choosing or accepting a new dependency or its licence.
- Deciding the spec, the acceptance criteria and what is out of scope.
- Handling credentials, personal data or security incidents.

## Traceability

Every commit has a `Spec:` line (for example `Spec: SPEC-12` or `Spec: #34`), enforced by a commit-msg hook. Agent-assisted commits carry a `Co-Authored-By:` trailer naming the tool. For each task the author keeps a session record (a short summary of the prompts, decisions and checks, or the transcript where the tool provides one) with the pull request, so work can be audited and explained later.

## Approvals

A named person approves plans for large tasks, destructive commands, dependency changes, merges and releases. Each approval, and each denial, is recorded in the pull request or ticket with who, when and what evidence was seen. Silence is never approval.

## Rollout

1. Pilot: three experienced engineers use agents for four weeks on non-critical repositories, with the shared instruction file and this policy.
2. Review the pilot: compare review time, defects and cost; fix the instruction file and the policy.
3. Team: roll out to the whole team with onboarding (the course labs and a pairing session) and the commit hook installed.
4. Review again after one quarter before extending to critical repositories.

## Owner and review

The engineering lead owns this policy. It is reviewed every quarter and after any incident; anyone may propose a change as a pull request. Next review: 2027-03-31.
````

## Exercise 1
Who wrote it and with which tool: the commit author and the `Co-Authored-By:` trailer. Against which spec: the `Spec:` line. Who reviewed it: the pull request's review record (Review rules). Who approved the merge: the approval record (Approvals). What the agent was asked and what was checked: the session record (Traceability). If one question has no answer, the policy has a gap.

## Exercise 2
(1) `git commit --no-verify` skips the hook: add the same check in CI so a push is rejected (a tool). (2) `Spec: SPEC-0` or an id that does not exist: check ids against the tracker in CI, and have reviewers read the reference (tool and review). (3) A false `Co-Authored-By` omission: culture and review; the policy explains why honesty about tool use matters and nobody is punished for using an agent.

## Exercise 3
Move on only if the criteria you set before the pilot are met. Example criteria: escaped defects do not rise, review time is within an agreed bound, no security incident, and at least most pilots would keep using agents. Doubled review time with fewer escaped defects may be an acceptable trade, but needs a plan (smaller pull requests, better instruction files); two unhappy pilots need listening to before you widen. Extend the pilot rather than scale blindly.

## Exercise 4
Typical defences: merge and release approvals (accountability cannot be delegated); dependency and licence decisions (legal and security consequences); the spec (it defines what "right" means); credentials, personal data and incidents (high stakes, low tolerance). One that may loosen: approving trivial merges (documentation fixes) once tests, CI and a second reviewer are trusted. The condition must be written down and reviewed.

## Exercise 5
Day 1: read the policy and the instruction files; set up tools and the commit hook. Day 2: a no-agent kata and a walkthrough of one module (M05-04). Day 3: a first small task with an agent, with the spec written first. Day 4: review someone else's agent-written pull request with the checklist (M03-07). Day 5: present what they learned, what surprised them, and one proposed change to the policy.

## Self-check
1. Reconstruct what happened, who decided, and what was checked, so you can fix the cause and not only the symptom.
2. So reviewers know to look harder, auditors can find agent work, and the team can measure what agents contribute.
3. Because people only follow what they can remember and read.
4. To learn cheaply with experienced people, fix the policy, and gather evidence before the whole team depends on it.
5. It can be skipped; a second, central check (CI) and review are needed.
