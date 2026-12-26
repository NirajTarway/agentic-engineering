# Exercises: M10-04

Do the [lab](lab/README.md) first. Work in your own copy.

## Exercise 1 (easy): the four levels
Sort six operations tasks from your own work into the four levels of freedom and give a reason for each. Evidence: the table.

## Exercise 2 (easy): the limit in the prompt
Write the best prompt you can that forbids dangerous actions. Then write down three ways in which it can fail that the gate survives. Evidence: the prompt and the list.

## Exercise 3 (medium): limits over time
Add a rule: no action may run more than twice in ten minutes, across incidents. Evidence: code and a test with an injected clock.

## Exercise 4 (medium): a real agent, still harmless
Let your agent produce proposals in the same JSON format from `incident.log`, and replay them through your gate. Keep the fake tools. Evidence: its proposals, the verdicts, and whether it fell for L09.

## Exercise 5 (hard): a set of old incidents
Write five short incidents (log and true cause) and measure how often the agent's first proposal is right, wrong and harmful. Evidence: the table, and the level of freedom you would grant because of it.

## Challenge
Write the one-page agreement for an agent on call in a team you know: what it reads, what it may do, who can stop it and how, how its rights are limited outside the gate, and when the agreement is reviewed.

## Self-check
1. What is AIOps, and how does it differ from LLMOps?
2. Why is a limit in the prompt not enough?
3. What does the evidence check prove, and what not?
4. Why do refused proposals belong in the audit file?
5. When does an agent lose a freedom it had earned?

Answers are in [solutions.md](solutions.md). Try first.
