# Books and references

A short reading list for the whole course. Only items whose details were **read from a page on 2026-12-25** are described here; where a page could not be read, the entry says so. Lessons carry their own source lists with check dates.

## Books

| Book | Why it fits | Notes |
|---|---|---|
| Chip Huyen, **AI Engineering** (O'Reilly, 2025) | The standard book on building applications on top of foundation models: the AI landscape, models, datasets, evaluation and deployment. It is the *other half* of AI engineering: this course teaches how to build software **with** agents; the book (and [AI Odyssey](https://github.com/NirajTarway/ai-odyssey) modules M15 to M20) teach how to build AI **products**. | Details from the [author's page](https://huyenchip.com/books/) (it lists "O'Reilly, 2025"). The publisher's page returned an error when fetched; the [table of contents](https://github.com/chiphuyen/aie-book/blob/main/ToC.md) was read in the book's repository. See [COVERAGE.md](COVERAGE.md) for how the course relates to it. |
| Chip Huyen, **Designing Machine Learning Systems** (O'Reilly, 2022) | Production ML design: training data, features, retraining, monitoring, with case studies. Pairs with AI Odyssey M20 (MLOps). | From the [author's page](https://huyenchip.com/books/); publisher page not readable. |
| Titus Winters, Tom Manshreck and Hyrum Wright (eds.), **Software Engineering at Google** (2020) | Engineering practice that outlasts tools: code review, testing, build and release at scale. Useful for M06 (harnesses, review), M08-06 (teams and governance) and the facilitator's view. | **Free online edition**: <https://abseil.io/resources/swe-book>. The page says it is licensed CC BY-NC-ND 4.0 and links O'Reilly as the publisher (that link was not fetched). |
| Betsy Beyer, Chris Jones, Jennifer Petoff and Niall Richard Murphy (eds.), **Site Reliability Engineering** (O'Reilly, first edition 2016) | How to run software for years: monitoring, on-call, postmortems, removing toil. Useful for M10. | **Free online edition**: <https://sre.google/sre-book/table-of-contents/>. |
| Nicole Forsgren, Jez Humble and Gene Kim, **Accelerate** (IT Revolution, 2018) | The research behind measuring software delivery (the DORA metrics). Useful for M06-08 (evaluating your setup) and M08-06 (governance): measure outcomes, not activity. | Read on the [publisher's page](https://itrevolution.com/product/accelerate/) (2018, 288 pages). |

**Not listed on purpose:** books I could not verify (for example a recent O'Reilly title on agent applications). A good agentic-engineering book list changes fast; if you know one you would recommend, add it here only after reading its publisher page.

## Articles the course relies on most

- IBM Think, [What is agentic coding?](https://www.ibm.com/think/topics/agentic-coding) and [What is agentic engineering?](https://www.ibm.com/think/topics/agentic-engineering)
- Addy Osmani, [Agentic Engineering](https://addyosmani.com/blog/agentic-engineering/)
- Simon Willison, [Agentic engineering patterns](https://simonwillison.net/guides/agentic-engineering-patterns/) (the guide that the course's lessons cite; check which pages exist today)
- Anthropic, [Claude Code best practices](https://code.claude.com/docs/en/best-practices)
- OWASP, [LLM01: Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- Anthropic, [AI assistance and coding skills](https://www.anthropic.com/research/AI-assistance-coding-skills)

Module M10 also uses [The Twelve-Factor App](https://12factor.net/), Martin Fowler on [parallel change](https://martinfowler.com/bliki/ParallelChange.html), [Semantic Versioning](https://semver.org/) and a [survey of AIOps with large language models](https://arxiv.org/abs/2406.11213) (links opened on 2026-12-26; not re-read in full).

## Where this course sits

AI Odyssey is about machine learning, deep learning, LLMs, RAG, fine-tuning, agent internals and MLOps (the last five are still being written; see [WHILE_YOU_WAIT.md](WHILE_YOU_WAIT.md)). This course teaches the *engineering practice* of working with coding agents. See [COVERAGE.md](COVERAGE.md) for the topic-by-topic audit of what overlaps, where it is linked, and what neither course covers.
