# Solutions: Chapter 9, Harnesses

Open-ended answers vary; these say what a good answer contains.

## Exercises

1. Most projects have tests and little else. Seeing a check fail is the habit: plant a defect, watch it fail, remove it. Any part you have never seen fail is a hope, not a harness.
2. A good guard is automatic: for example a script in CI that fails if the test count falls or if `noqa`/`skip` appears in a diff. Humans decide the exceptions.
3. A sensible answer: run tests allow; install a package ask; delete a file ask (deny outside the project); push ask or deny; read `.env` deny. The reasons that matter are worst case and reversibility.

## Self-check

1. So that they are an independent target; if the agent writes both, the tests can only agree with its guess.
2. A sandbox limits what the agent can *reach*, whatever it tries. A permission rule limits what it may *attempt*. Use both and write down the gaps.
