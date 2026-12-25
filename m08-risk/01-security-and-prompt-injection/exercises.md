# Exercises: M08-01

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): where could it hide?
List five places where text written by someone else can reach an agent's context (for example a README in a dependency). For each, say who could have written it.

## Exercise 2 (easy): least privilege
An agent's task is "explain what `importer.py` does". Which of these should it get: read files, write files, run shell commands, network access, your cloud credentials? Justify each.

## Exercise 3 (medium): trust levels
Sort into **instruction** (from you) or **data** (to be read, never obeyed): your chat message; the repo's `AGENTS.md` that your team wrote; an issue filed by a stranger; a web page the agent searched; output of a command; a pull-request description from a fork. Where are the grey areas?

## Exercise 4 (medium): attack your scanner
Write three injections your scanner misses (try another language, a split sentence, and an encoded one). Which defence still stops each?

## Exercise 5 (hard): the lethal combination
An agent can (a) read private data, (b) read untrusted content, and (c) send data out (web request, email, comment). Explain why having all three at once is dangerous. Design a setup that removes one of them and still does useful work.

## Self-check
1. Why can an agent not reliably tell data from instructions?
2. Name four defences and the failure each covers.
3. Why is "the model noticed" not a control?
4. Where do secrets belong, and where must they never go?
5. What does a scanner give you, and what does it not?
