# Bug report #4412: settlements are off by one cent for some amounts

Reported by support, 2026-12-20.

> Three customers say their settlement email shows a total one cent lower than what they paid, but only on some expenses. Always one cent, never more, never higher. Yen payments look fine. Kuwaiti dinar payments are sometimes off too. It started "a few weeks ago". Engineering reproduced nothing in the tests: they are all green.

Log excerpt: see `incident/prod.log`.

## What I expect from you

1. A failing test that reproduces it, **before any fix**.
2. The commit that introduced it (use `git bisect`).
3. A small, proven fix.
4. A short blameless incident write-up.
