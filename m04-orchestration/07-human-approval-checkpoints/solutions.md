# Solutions: M04-07

Your policy will differ; compare the reasoning, not the wording.

## Reference `CHECKPOINTS.md`
````markdown
# Checkpoint policy: Tally release pipeline

## Policy

One row per step of `release.py` (S0 to S9). Approval is `yes` only where a wrong "go" is costly or hard to undo.

| Step | Category | Approval | Approver | Evidence |
|---|---|---|---|---|
| S0 | plan | yes | release manager | the written plan: version number, scope, list of steps in order, and what is out of scope |
| S1 | read-only | no | none | test results are shown in the log anyway |
| S2 | local-edit | no | none | the version change is one line in the pull request diff |
| S3 | dependency | yes | maintainer | diff of requirements.txt, the licence and maintainers of the new package, and why it is needed |
| S4 | local-edit | no | none | the changelog is reviewed as part of the release pull request |
| S5 | destructive | yes | release manager | the exact list of paths to be deleted and a note that dist/ can be rebuilt |
| S6 | build | no | none | a repeatable local build that changes nothing outside dist/ |
| S7 | merge | yes | maintainer | the full release pull request diff, green CI status and the test summary from S1 |
| S8 | tag | no | none | the tag is created on the merged commit and can be deleted before publishing |
| S9 | release | yes | release manager | the built file list and checksums, the tag, the changelog, and a statement that publishing cannot be undone |

## Fatigue

Only five of the ten steps ask for a person: the plan, a new dependency, deleting files, the merge and the publish. Read-only, local and repeatable steps run on their own and are logged, so each question that does appear is rare enough to be read. Each prompt shows concrete evidence (a diff, a list of paths, a checksum) rather than "continue?", and we review the rate: if people approve everything within seconds, the checkpoint is moved or removed.

## Traceability

Every decision, approved or denied, is written to the dry-run log file DRYRUN_LOG.md with the step, the person's name and the time, and the log is committed with the release pull request. Six months later an auditor can see who approved the dependency and the publish, what evidence was shown, and which version of this policy applied, because the log records the policy hash.
````

## Exercise 1
1. none (read-only). 2. before a destructive command. 3. before a dependency change. 4. none: opening a pull request is the proposal; the checkpoint is the merge. 5. before merge (a person is doing it). 6. none (local, easy to review in the diff).

## Exercise 2
Approvals in under two seconds mean nobody is reading: the checkpoint is a ritual. The real protection is now whatever else exists (tests, review at merge). Redesign: no approval for file edits inside the working branch (they are reviewed in the diff); approval for the plan, for deleting or overwriting outside the branch, for dependency changes, for merge; each shows concrete evidence; review the approval timings monthly.

## Exercise 3
(a) "Release v1.0.0: 14 files, checksums attached, tag v1.0.0, tests green. Publishing cannot be undone. Approve?" (b) "Delete these 3 paths: dist/, build/, .cache/ (listed). All can be rebuilt. Approve?" (c) "Add rich 13.x to requirements.txt: diff shown, MIT licence, 3 maintainers, needed for the table output. Approve?"

## Exercise 4
From the reference log you can see the person's name and the time of the S3 approval, and the policy hash, which identifies the policy version. The evidence shown is in the policy's Evidence column for that version. If the log says only "approved", you cannot tell who, when, what they saw, or which rules applied, and a later change to the policy would make the log unreadable.

## Exercise 5
(a) Requester is approver: allowed for low-stakes steps; for S9 require a second person. (b) Absent approver: a named deputy with the same role, recorded as such; never "skip the step". (c) Old approval: it expires (for example after a few hours or when the evidence changes); a new commit or a changed file list needs a new approval.

## Self-check
1. Silence might mean the person is away or confused; treating it as yes turns a missing person into consent.
2. Steps whose wrong "go" is costly, wide in reach or irreversible.
3. Frequent, vague, almost-always-yes prompts worsen it; rare prompts with evidence, fail-closed behaviour and periodic review improve it.
4. The step, who, when, the evidence shown, the policy version, and the decision (also denials).
5. A control must be independent of the thing it controls; an agent approving itself checks nothing.
