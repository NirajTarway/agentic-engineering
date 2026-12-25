# Solutions: Chapter 12, Risk

Open-ended answers vary; these say what a good answer contains.

## Exercises

1. An honest table beats a reassuring one. The usual fix is to remove the exit (no outbound actions without approval) or the private data (read-only access to a copy).
2. A complete check includes the registry page, the source repository, the date of the last release, the licence and whether the standard library or an existing dependency already does the job.
3. A good rule is small and scheduled, with an observable record (a log, a commit). Rules like "stay sharp" cannot be kept or broken.

## Self-check

1. Because the model has no reliable way to tell data from instructions, so an instruction hidden in data may be followed. Controls must work even when the model is fooled.
2. A spec reference in every commit message, enforced by a hook, because it needs no new tool and can be checked mechanically.
