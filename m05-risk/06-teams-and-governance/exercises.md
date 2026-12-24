# Exercises: M05-06

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): can you audit it?
Six months from now an incident traces to a function. List the questions you would need to answer (who wrote it, with which tool, against which spec, who reviewed it, who approved the merge) and which part of your policy gives each answer.

## Exercise 2 (medium): loopholes
Name three ways your commit hook can be bypassed or satisfied by an empty gesture (`Spec: SPEC-0`). For each, say whether you would close it with a tool, with review, or with culture.

## Exercise 3 (medium): the rollout
Your pilot ended with these results: review time per pull request doubled, defects found in review rose, escaped defects fell, and two pilots were unhappy. Do you move on to the whole team? Write the criteria you would have set **before** the pilot.

## Exercise 4 (medium): what is never delegated
Defend or challenge each item on your "Never delegated" list. Which one might become delegable later, and what would have to be true?

## Exercise 5 (hard): onboarding
Plan a one-week onboarding for a new engineer joining a team that uses agents: day by day, covering the policy, the instruction files, a no-agent kata (M05-05), a review practice (M03-07) and a first small task.

## Self-check
1. What does "traceability" let you do after an incident?
2. Why mark agent-assisted commits?
3. Why must a policy be short?
4. Why start with a pilot?
5. Why can a local hook never be your only control?
