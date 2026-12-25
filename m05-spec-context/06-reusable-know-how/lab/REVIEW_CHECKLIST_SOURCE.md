# The course's review checklist (the raw material)

Use this as the source for your reusable review prompt. These are the checks from the course so far (M03-03, M04-04, M05-05).

1. Read the **whole** diff, not only the feature (`git diff --stat`, then every line).
2. Was every change **asked for**? Name anything outside the ticket.
3. Do the tests check the **behaviour**, or only what the code happens to do?
4. Try **one input the tests do not use** (empty, zero, two of the same thing, a huge number).
5. Compare the **description** with the diff. Find one claim you can check.
6. Is **money** integer cents? No floats, no `round()`.
7. Did any **public name or signature** change or disappear? (Check the docs for outside users.)
8. Any **new dependency**, generated file edited by hand, or test weakened?
9. Can you **explain** every changed line? If not, it does not go in.
10. Write a **verdict**: approve or request changes, with a specific reason and what would make it a yes.
