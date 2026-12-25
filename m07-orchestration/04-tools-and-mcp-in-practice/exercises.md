# Exercises: M07-04

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): talk to it by hand
Start the server in a terminal and send it three lines of JSON (an `initialize`, a `tools/list` and a `tools/call` for `list_tables`). **Evidence:** your three lines and the three replies.

## Exercise 2 (easy): what does it log?
Find out where the server writes logs and what it writes. Why does the protocol forbid anything else on standard output? **Evidence:** 3 sentences.

## Exercise 3 (medium): attack it
Try five ways to make the server change the database (other statements, comments, multiple statements, a write inside a `WITH`). **Evidence:** the five attempts and what stopped each. Which layer stopped which?

## Exercise 4 (medium): add a tool, then audit it
Add a fourth, read-only tool (for example `expense_count`) to a **copy** of the server. Update the risk table. **Evidence:** the diff, and the table row.

## Exercise 5 (hard): a risky tool, safely
Imagine the server also had a `run_update` tool. Write the policy under which you would allow it: where it runs (a copy?), what needs your approval each time (M07-07), what is logged. **Evidence:** the policy page.

## Challenge
Choose a real MCP server you might use (documentation, issue tracker, browser). Do the audit from this lab: read its source or documentation, list its tools and their risks, and decide whether to install it. **Evidence:** a one-page audit and your decision.

## Self-check (5 questions)
1. What does an MCP server give an agent?
2. Why read-only first?
3. Why is text returned by a tool "untrusted" input?
4. Why check what a server can do before installing it?
5. Why use absolute paths when registering a local server?
