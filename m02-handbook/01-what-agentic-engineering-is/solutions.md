# Solutions: Chapter 1, What agentic engineering is

Open-ended answers vary; these say what a good answer contains.

## Exercises

1. A good answer says: agents do scoped implementation and iteration; people own the spec, the verification and what ships. *Not* part of it: pasting prompts and trusting the result, or handing over decisions about what to build or whether to release.
2. A good answer gives, for each task, a fact such as who depends on it, how long it will live, who is hurt if it is wrong, or whether you can see at a glance that it is right. "It felt important" is not a fact.
3. Something like: "Review matters more now, because code arrives faster than anyone can read it. If we skip it, nobody will understand what is in production."

## Self-check

1. Typing, drafts, prototypes and trying alternatives got cheaper. Review, understanding, assurance and maintenance did not.
2. Any two of: other people depend on it; it will live for months; it handles money, data or security; being wrong would not be visible; it touches code you do not understand.
