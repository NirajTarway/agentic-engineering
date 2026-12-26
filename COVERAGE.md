# Coverage and overlap audit

Audit date: **2026-12-25**; updated on **2026-12-26** for module M10 (now 52 lessons). Method: I compared this course's 47 lessons and 13 Handbook chapters with the lesson titles and module structure of the local AI Odyssey repository (M00 foundations to M20 MLOps), and checked which lessons point to each other. I read lesson **titles and structure**, not every AI Odyssey lesson line by line, so "overlap" below means topic overlap judged from titles and the course's own knowledge of them.

**Rule applied:** never skip a topic that AI Odyssey already teaches; link to it and teach only the new angle.

## 1. Overlap with AI Odyssey

| Topic | AI Odyssey lesson | This course | How it is handled |
|---|---|---|---|
| First steps with Python | [00-python/01 Setup](https://github.com/NirajTarway/ai-odyssey/tree/main/00-foundations/00-python/01-setup), [02 Python basics](https://github.com/NirajTarway/ai-odyssey/tree/main/00-foundations/00-python/02-python-basics), [03 Functions, modules, errors and files](https://github.com/NirajTarway/ai-odyssey/tree/main/00-foundations/00-python/03-functions-modules-errors-files) | [M01-01](m01-python/01-python-essentials/README.md), [M01-02](m01-python/02-environments-and-dependencies/README.md) | Linked from both lessons (added in this audit). This course teaches reading agent code, project environments and `uv`, not first programming. |
| Git and GitHub | [00-python/07 Git and GitHub for learners](https://github.com/NirajTarway/ai-odyssey/tree/main/00-foundations/00-python/07-git-github) | [M01-07](m01-python/07-git-and-github-for-projects/README.md), [M03-03](m03-setup/03-git-as-your-safety-net/README.md) | Linked. This course adds `.gitignore`, secrets in history and Git as an agent safety net. |
| Notebook to project | [20-mlops/01 From notebook to project](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/01-notebook-to-project) | [M01-03](m01-python/03-a-modern-project/README.md) | Linked (added in this audit). Same subject from a different starting point. |
| How LLMs work; their limits | [15-nlp-llm/03](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/15-nlp-llm/03-how-llms-work), [07 LLM limitations](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/15-nlp-llm/07-llm-limitations) | [M04-03](m04-introduction/03-how-a-coding-agent-works/README.md), [Handbook ch 3](m02-handbook/03-how-a-coding-agent-works/README.md) | Linked to M19; the model internals stay in AI Odyssey. |
| Tool use, agent loops, building an agent | [19-agents/01 to 03](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents) | [M04-03](m04-introduction/03-how-a-coding-agent-works/README.md), [M06-06](m06-harnesses-loops/06-loops-and-stop-conditions/README.md) | Linked. AI Odyssey: how an agent is built. This course: how to *work with* one and bound its loop. |
| MCP and frameworks | [19-agents/04](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents/04-agent-frameworks-mcp) | [M07-04](m07-orchestration/04-tools-and-mcp-in-practice/README.md) | Linked. This course audits and uses a tool; it does not build servers. |
| Multi-agent systems | [19-agents/05](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents/05-multi-agent-systems) | [M07-01](m07-orchestration/01-when-one-agent-isnt-enough/README.md), [M07-02](m07-orchestration/02-sub-agents-and-leader-worker/README.md) | Linked from M07-02. This course is about when to split work and how to review it. |
| AI safety and guardrails | [19-agents/07](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents/07-ai-safety-guardrails-responsible) | [M08-01](m08-risk/01-security-and-prompt-injection/README.md) | Linked. |
| Evaluating LLM applications | [16-prompt-rag/07](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/07-evaluating-llm-applications) | [M06-08](m06-harnesses-loops/08-evaluating-your-agent-setup/README.md) | Linked. Different object: AI Odyssey evaluates an LLM *application*; M06-08 evaluates your *agent setup*. |
| Serving and deploying | [20-mlops/03](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/03-serving-models-fastapi-streamlit), [06 Deploying an LLM application](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/06-deploying-llm-application) | [M09-02](m09-practice/02-greenfield-service/README.md) | Linked. M09-02 builds a small HTTP service from spec to release; it does not teach model serving. |
| Docker, monitoring, operations | [20-mlops/04 Docker basics](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/04-docker-basics), [05 Monitoring, data drift and retraining](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/05-monitoring-data-drift-retraining) | [M10](m10-operations/README.md) | Linked from the module page. AI Odyssey: containers and model monitoring. M10: deploying, undoing, operating and maintaining software that an *agent* wrote, and letting an agent help on call. |
| Canary statistics, SLOs, AIOps, model retirement | (sister course) [AI Engineering E09](https://github.com/NirajTarway/ai-engineering/tree/main/e09-deploy-operate-maintain) | [M10-01](m10-operations/01-deploying-what-an-agent-built/README.md) to [M10-05](m10-operations/05-maintenance-with-agents/README.md) | Linked. E09 runs a *product with a model inside*; M10 is about ordinary software and the agent as a helper. |
| Tokens and API cost | [15-nlp-llm/06 Using hosted LLM APIs](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/15-nlp-llm/06-using-hosted-llm-apis) | [M08-02](m08-risk/02-cost/README.md) | Linked from M08-02 (added in this audit). |
| Prompt engineering | [16-prompt-rag/01 and 02](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag) | [M05-05](m05-spec-context/05-plan-before-you-build/README.md) (prompt pattern) | Not a repeat: AI Odyssey teaches prompting as a technique; M05 teaches specs, plans and context for coding agents. Linked from M05-05 (added in this audit). |

## 2. Overlap inside this course

| Topic | Where it appears | Resolution |
|---|---|---|
| pytest and tests | [M01-05](m01-python/05-testing-with-pytest/README.md) and [M06-01](m06-harnesses-loops/01-tests-as-definition-of-done/README.md) | M01-05: mechanics and mutants. M06-01: tests as the agent's *definition of done*. Cross-linked in this audit. |
| ruff and mypy | [M01-06](m01-python/06-code-quality-ruff-and-mypy/README.md) and [M06-03](m06-harnesses-loops/03-static-checks/README.md) | M01-06: configure the tools without silencing. M06-03: run them as a gate for agent work. Cross-linked. |
| Git | [M01-07](m01-python/07-git-and-github-for-projects/README.md) and [M03-03](m03-setup/03-git-as-your-safety-net/README.md) | M03-03: undo agent work. M01-07: repositories for projects, secrets. Cross-linked. |
| `AGENTS.md` | [M01-09](m01-python/09-start-a-project-the-agentic-way/README.md) and [M05-03](m05-spec-context/03-repo-instruction-files/README.md) | M01-09 introduces it; M05-03 teaches writing and testing it. Cross-linked. |
| Secrets and injection | [M06-04](m06-harnesses-loops/04-sandboxes-and-permissions/README.md) and [M08-01](m08-risk/01-security-and-prompt-injection/README.md) | M06-04: permissions policy. M08-01: attacks and the three-part leak. Cross-linked. |
| The Handbook | [M02](m02-handbook/README.md) and all lessons | Deliberate: a consolidated reference that links to the lessons and does not copy them. |

## 3. What neither course covers

If "AI engineering" means building *products* on foundation models (the subject of Chip Huyen's *AI Engineering*; see [REFERENCES.md](REFERENCES.md)), these topics are thin or absent in both courses. This list was first made from the book's author-page description; its [public table of contents](https://github.com/chiphuyen/aie-book/blob/main/ToC.md), read later on 2026-12-25, has chapters on all of these topics:

- **Dataset engineering** for LLM applications (curation, synthetic data, annotation): AI Odyssey covers data science and classical ML data work, not this angle.
- **Inference optimisation** (latency, throughput, quantisation, batching, caching) beyond running a model locally.
- **Systematic evaluation methods** (AI-as-judge, comparing models with benchmarks, evaluation pipelines) beyond AI Odyssey's lesson 16-07 and this course's M06-08.
- **Architecture of AI applications and user-feedback loops** at the system level (gateways, routing, caching, guardrails around products).
- **Agent *application* design** (planning, memory and tool design for products): AI Odyssey M19 covers the basics; this course deliberately does not.

**Decision (2026-12-25, user):** these topics became a separate, third course, **[AI Engineering: Building AI Products](https://github.com/NirajTarway/AI-Engineering)** (9 modules, 44 lessons and a capstone; same topic areas as the book, original lessons, offline labs). This course and AI Odyssey keep their scope.

**Left out on purpose in all three courses (2026-12-26):** Kubernetes, infrastructure as code and the tools of one cloud. They depend on a platform; learn them from its own documentation.

## 4. Follow-ups from this audit

- Re-run the audit when either course gains lessons.
- Check that the AI Odyssey URLs still resolve when either repository is reorganised.
