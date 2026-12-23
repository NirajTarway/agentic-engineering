# Exercises: M04-07

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): sort the actions
For each action say which checkpoint (if any) fits: *plan approval, before a destructive command, before a dependency change, before merge, before release, none*.
1. The agent runs `pytest`. 2. The agent runs `git clean -fdx`. 3. The agent adds a library. 4. The agent opens a pull request. 5. A maintainer clicks "Merge". 6. The agent edits a comment in a source file.

## Exercise 2 (medium): the rubber stamp
A team asks for approval before **every** file the agent edits. After a week, the approvers answer in under two seconds. Explain what has gone wrong, what the real protection is now, and redesign the policy in five lines.

## Exercise 3 (medium): evidence
Rewrite these vague prompts so the approver sees evidence: (a) "Continue with release? [y/n]" (b) "The agent wants to delete files. Allow?" (c) "Dependency change. OK?"

## Exercise 4 (medium): traceability
A published package turns out to contain a bad dependency. Using only your `DRYRUN_LOG.md` and `CHECKPOINTS.md`, answer: who approved it, when, what they were shown, and which policy applied? What is missing if the log has only "approved"?

## Exercise 5 (hard): who approves
Your policy says the release manager approves S9. The release manager is also the person who asked the agent to prepare the release, and is on holiday. Design the rule for (a) the approver being the requester, (b) an absent approver, (c) an approval that is more than a day old.

## Self-check
1. Why is "no answer" treated as deny?
2. Which steps deserve a checkpoint, and by what test?
3. What makes approval fatigue worse, and what makes it better?
4. What must an approval record contain?
5. Why can an agent never be its own approver?
