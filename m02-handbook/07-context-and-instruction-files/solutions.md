# Solutions: Chapter 7, Context engineering and instruction files

Open-ended answers vary; these say what a good answer contains.

## Exercises

1. Good lines are concrete: "Run tests with `python -m pytest -q`" prevents a wrong command; "never edit `migrations/`" prevents a damaging change. Lines like "write clean code" prevent nothing and can go.
2. A good omission is a large file the task does not touch, or the history of a decision: it costs attention and adds nothing. Pointing to it ("see docs/arch.md") is enough.
3. For example "always run the linter" becomes a pre-commit hook or a CI step. Enforcement happens even when the agent forgets or the session is fresh.

## Self-check

1. The agent follows it faithfully, so it acts on something false with confidence. No context at least leaves it to look for itself.
2. An instruction asks; a check enforces and can fail. Use instructions for what to do, checks for what must be true.
