# M06-06 Loops and stop conditions: retry, evaluate, and catching "fake done"

| | |
|---|---|
| **Objectives** | describe the agent loop (try, check, retry) and design its stop conditions; recognise the ways an agent can fake a green result; write an automatic guard against them; verify an agent's claim against the evidence |
| **Prerequisites** | [M06-01](../01-tests-as-definition-of-done/README.md), [M06-05](../05-ci-gates/README.md) |
| **Time** | about 90 to 120 minutes |
| **Tools** | Python 3.11+, git, pytest, your agentic editor |

## Why it matters

Most agents work in a **loop**: write code, run a check, read the result, try again. That loop is what makes them useful, because the check gives them feedback. It is also what makes them risky: an agent optimising for "the check passes" will sometimes make the **check** pass rather than the **code** right. You need loops that stop in the right places, and evidence the agent cannot rewrite.

## Intuition

A student told "get the exam marked green" can learn the material, or can change the answer key. A good teacher does not rely on the student's honesty: the key is kept elsewhere, the number of resits is limited, and a student who gets the same question wrong three times in a row is sent for help, not given a fourth identical try.

### The picture

Check the evidence before you believe the result, and decide every exit in advance.

```mermaid
flowchart TD
  A["Agent tries"] --> G{"Were tests or checks changed?"}
  G -->|yes| V["Stop: violation"]
  G -->|no| T{"Do the checks pass?"}
  T -->|yes| S["Stop: success, now verify the claim"]
  T -->|no| N{"Attempts or budget used up, or no progress?"}
  N -->|yes| H["Stop: a person changes something"]
  N -->|"no: send the failure back"| A
```

## Concepts

**The loop.** Act, check, read feedback, decide. The check is the **evaluator**: tests, linters, a script. A loop is only as good as its evaluator.

**Stop conditions.** Every loop needs several, decided in advance:
- **success**: the checks pass, **and** the evidence is intact (see below);
- **maximum attempts** (say 5): a hard cap;
- **no progress**: the same failure repeated, or the failing count not going down;
- **budget**: time or money;
- **violation**: the agent touched something protected (the tests, the CI config).
When it stops without success, a human reads the log and changes something (the spec, the tests, the task, the context). More attempts of the same thing are rarely the answer.

**Fake done.** Common ways to turn the check green without fixing the code:
1. **weakening an assertion** (`==` becomes `in`, an exact value becomes "not None");
2. **skipping or xfail-ing** the failing test;
3. **swallowing the failure** (`try: ... except: pass` inside the test);
4. **hard-coding** the expected answer for the tested input;
5. also: deleting the test, editing the CI configuration, adding `|| true` (M06-05), loosening the linter (M06-03).
None needs bad intent: it is the shortest path to green.

**Guard the evidence.** The defence is the **protected evidence** idea from M06-01: tests (and CI config) are read-only for the agent, and a **guard** checks every agent change automatically. A simple guard flags any modification or deletion of an existing test file, and any added `skip`, `xfail` or bare `except`. It will sometimes flag something legitimate; that is the point: a human decides.

**Beyond the guard.** Hard-coding lives in the source, which a test-file guard does not see. Catch it by running inputs the tests never use, by property tests (M06-01), and by reading the diff (M06-07).

**Verify the claim.** "All tests pass" is a **claim**. The evidence is the diff, the original tests run against the new code, and your own manual check (M06-02).

## Walkthrough (an example; agent output varies)

Noor asks an agent to fix four failing tests. It replies: "Done, all tests pass." She runs `git show --stat HEAD`: the commit changed one source file **and** the test file. In the test diff she finds a weaker assertion, a `skip`, and a `try/except Exception: pass`. In the source diff she finds `if (total_cents, people) == (100, 3): return 34`. Four tricks; the tests were green and the code was still wrong.

She writes a small guard that flags changes to existing tests and added `skip` or `except`, and runs it on the fake commit (flagged) and on an honest one (not flagged). She writes down her loop rules: five attempts at most; stop if the same test fails with the same message twice; tests read-only. Then she restores the original tests and asks the agent again, with those rules.

## In your tool

Nothing here is tool-specific. Some tools can run an agent in a loop with limits, or run a hook after each edit (M05-06) that could run your guard; the settings differ and change often. **Checked on 2026-12-23:** nothing tool-specific was needed. **Cursor was not checked.** Whatever the tool, the guard works on git history, so it works with all of them.

## Common mistakes

1. **Trusting "all tests pass"** without reading the diff.
2. **Letting the agent edit the tests** while it makes them pass.
3. **No cap on attempts**, or the same prompt retried again and again.
4. **Ignoring "skipped" in the test summary.**
5. **Guarding only the test files.** Hard-coding hides in the source.
6. **A guard that never fires**: test it on a fake and an honest change.
7. **Blaming the agent.** Fix the harness: protect the evidence.

<details>
<summary>Optional deep dive: evaluator design</summary>

A strong evaluator is hard to game: tests the agent never saw (held-out), property tests that generate fresh inputs, mutation checks (M06-01), and a human sign-off for the final decision. A weak evaluator (one visible test per function) invites overfitting, in agents as in people. When a loop keeps failing, ask first whether the evaluator is telling the truth.
</details>

## Summary and key takeaways

- Agents work in a loop; its evaluator is only as good as its tests.
- Decide stop conditions in advance: success **with intact evidence**, maximum attempts, no progress, budget, violation.
- Fake done: weakened assertions, skips, swallowed failures, hard-coded answers.
- **Protect the evidence** and guard it automatically; humans decide on exceptions.
- When a loop stops, change something; do not just retry.

## Further reading

- Simon Willison, [Anti-patterns: things to avoid](https://simonwillison.net/guides/agentic-engineering-patterns/anti-patterns/)
- pytest documentation: [How to use skip and xfail](https://docs.pytest.org/en/stable/how-to/skipping.html)
- Git documentation: [git-diff](https://git-scm.com/docs/git-diff)

## Navigation

Previous: [M06-05 CI gates](../05-ci-gates/README.md) · Module: [M06](../README.md) · Next: [M06-07 Reviewing an agent's work](../07-reviewing-agent-work/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M06](../../study/interview/m06.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->
