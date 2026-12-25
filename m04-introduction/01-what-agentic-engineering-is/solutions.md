# Solutions: M04-01

Your wording will differ. What matters is the **reasoning**: stakes, lifetime, dependents, and whether you can see that it works.

## The ten tasks

| # | Answer | Why |
|---|---|---|
| T1 | vibe | one night, nobody depends on it afterwards, and you will see it work on stage |
| T2 | **engineer** | real money; a rounding error looks right; customers are hurt |
| T3 | vibe | your own files, run once; you can check the result and keep a backup (commit or copy first) |
| T4 | **engineer** | thousands of dependents inherit your mistakes; others maintain it |
| T5 | *debatable* | see below |
| T6 | **engineer** | security: a wrong check is invisible until someone abuses it |
| T7 | *debatable* | see below |
| T8 | vibe | shown once, discarded, nothing real depends on it |
| T9 | *debatable* | see below |
| T10 | *debatable* | see below |

**The four debatable ones.**

- **T5 (one-off data cleaning feeding a customer report).** *Leans engineer.* One-off code feels like a throwaway, but its **output** leaves the building. Wrong numbers reach a customer. Compromise: vibe the script, engineer the verification: row counts before and after, spot checks, a written list of what was changed. Answering "vibe" with that compromise in your reason is a good answer.
- **T7 (internal dashboard for five people).** *Leans vibe at first.* Small audience, easy to correct, and wrong numbers are often noticed. It moves right if people start to make decisions from it (budget, hiring) or if it grows beyond the team. Good reasons mention the trigger that would change your mind.
- **T9 (a fun side project).** *Leans vibe now.* The stakes are yours alone. But "might become a product" is the catch: decide *when* you will switch. A sensible trigger: the first user who is not you, or the first time it touches money or personal data.
- **T10 (throwaway experiment that drives a team decision).** *Split it:* vibe the code, engineer the measurement. If the benchmark is wrong, the team picks the wrong library. Whichever label you chose, a good reason mentions the decision resting on the result.

**The one factor.** Most good answers name *the consequence of being wrong, and who bears it*. Others name "how long it will live" or "whether I can see at once that it works". All are fine if you explain why that factor outweighed the rest.

## Exercise 1
Check that every reason names a *cause* (who is hurt, how long, who depends on it), not a feeling ("seems risky"). *Why:* causes transfer to new situations; feelings do not.

## Exercise 2
Good answers are concrete: write acceptance criteria for what it does today and turn them into tests; add version control and a branch-per-change habit (M03-03); set up a simple check that runs before every change (a test run and, later, CI, M06); write down how to run and deploy it; find out who the 200 users are and what they rely on. *Why:* you cannot safely change something whose current behaviour nobody wrote down.

## Exercise 3
A strong answer takes the other side seriously (for T9: "if you never engineer it early, the rewrite later costs more than the early tests would have"). *Why:* the best test of a rule is arguing against it.

## Exercise 4
Cheaper: first drafts, boilerplate, throwaway prototypes, exploring an API, trying two designs. Same cost: reading the diff, understanding unfamiliar code, deciding what to build, maintaining it later, being sure it is correct. *Why:* anything that needs your *judgment* and *time* does not speed up with typing speed.

## Exercise 5
Vibe: the benchmark script. Engineer: criteria such as "both libraries get identical input (a fixed file checked into the repo)", "each runs at least ten times and we report median and spread", "the method and the versions are written down so someone can repeat it". *Why:* the criteria make the result something others can trust and re-run.

## Challenge
Look for a rule card with questions that have checkable answers ("does a decision or money depend on it?") and a record of where gut feeling and rule disagreed. A card that always agrees with your gut has not taught you anything; a card that sometimes overrules you has.

## Self-check answers
1. Agents do scoped implementation, execution and iteration; humans own architecture, specs, verification and what ships. *Revisit: Concepts.*
2. Vibe coding → agentic coding → agentic engineering. *Revisit: Concepts, "The spectrum".*
3. Cheaper: typing code, prototypes, trying alternatives. Still expensive: review, understanding, maintenance, being sure it is good. *Revisit: Concepts, "Writing code is cheap now".*
4. Engineer (at least the measurement): a decision with money behind it rests on the result, even though the code is thrown away. *Revisit: "Deciding per task", last row.*
5. Per task, and it can change as stakes change. *Revisit: Common mistakes 2 and 6.*
