# Solutions: Chapter 4, The engineer's job

Open-ended answers vary; these say what a good answer contains.

## Exercises

1. A good verdict is specific and conditional: "Block: the change edits test X to expect 5 instead of 4 and the spec does not say why. Restore it or cite the spec."
2. Typical ranking, hardest to fake first: a test that fails before and passes after (you watched both), real run output you reproduced, the bug reproduced by you, a trace to the spec, then the agent's statement. Any defensible ranking counts.
3. Where you got stuck is a comprehension gap: write it down and close it, or accept that you merged something you could not explain (Chapter 12, comprehension debt).

## Self-check

1. That you are answerable for it: you can explain it, you checked it, and you would defend the decision to ship.
2. The tests may check the wrong thing, may have been loosened in the same change, or may agree with the agent's own mistake.
