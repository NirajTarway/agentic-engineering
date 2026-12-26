# Glossary

Short definitions of the terms used across the course, with the lesson that teaches each.

| Term | Meaning | Lesson |
|---|---|---|
| **Agent** | A model that reads files, edits them and runs commands in a loop until it decides it is done | [M04-03](m04-introduction/03-how-a-coding-agent-works/README.md) |
| **Agentic editor** | An editor or command-line tool built around such an agent | [M03-01](m03-setup/01-choosing-an-agentic-editor/README.md) |
| **Agentic engineering** | Building software with agents while you own the spec, the checks, the review and what ships | [M04-01](m04-introduction/01-what-agentic-engineering-is/README.md) |
| **Spec** | A written statement of what to build, precise enough to check | [M05-01](m05-spec-context/01-writing-specs-and-acceptance-criteria/README.md) |
| **Acceptance criterion** | One testable sentence of a spec: given this, the system does that | [M05-01](m05-spec-context/01-writing-specs-and-acceptance-criteria/README.md) |
| **Instruction file** | A repo file (`AGENTS.md`, `CLAUDE.md` and similar) with the commands and rules an agent should follow | [M05-03](m05-spec-context/03-repo-instruction-files/README.md) |
| **Context window** | The text the model can see at once; everything it knows about your task must fit in it | [M05-04](m05-spec-context/04-context-engineering/README.md) |
| **Harness** | Everything around the agent that checks its work: tests, static checks, CI, permissions | [M06-01](m06-harnesses-loops/01-tests-as-definition-of-done/README.md) |
| **Definition of done** | The checks that must pass before work counts as finished | [M06-01](m06-harnesses-loops/01-tests-as-definition-of-done/README.md) |
| **Sandbox** | A limit on what the agent can touch, enforced by the system rather than by asking | [M06-04](m06-harnesses-loops/04-sandboxes-and-permissions/README.md) |
| **Gate** | A check that must pass before a change can merge | [M06-05](m06-harnesses-loops/05-ci-gates/README.md) |
| **Stop condition** | The rule that ends an agent loop: success, a budget, or no progress | [M06-06](m06-harnesses-loops/06-loops-and-stop-conditions/README.md) |
| **Leader and workers** | One agent plans and splits the work; others do the pieces | [M07-02](m07-orchestration/02-sub-agents-and-leader-worker/README.md) |
| **MCP** | A protocol for giving an agent extra tools and data sources | [M07-04](m07-orchestration/04-tools-and-mcp-in-practice/README.md) |
| **Worktree** | A second checkout of one repository, so parallel agents do not share files | [M07-05](m07-orchestration/05-parallel-agents-worktrees/README.md) |
| **Approval checkpoint** | A point where work stops until a human decides | [M07-07](m07-orchestration/07-human-approval-checkpoints/README.md) |
| **Workflow (graph)** | A program that fixes the steps, limits and approvals around an agent; LangGraph is a library for it | [M07-08](m07-orchestration/08-your-own-agent-workflow/README.md) |
| **Checkpointer** | Saves the state of a workflow after every step, so that it survives a restart | [M07-08](m07-orchestration/08-your-own-agent-workflow/README.md) |
| **Prompt injection** | Text in data the agent reads that tries to give it instructions | [M08-01](m08-risk/01-security-and-prompt-injection/README.md) |
| **Comprehension debt** | Code that exists and works but that nobody on the team understands | [M08-04](m08-risk/04-understanding-code/README.md) |
| **Characterisation test** | A test that records what existing code does now, right or wrong, so changes can be seen | [M09-03](m09-practice/03-brownfield-change/README.md) |
| **Bisect** | Searching history for the commit that introduced a bug, by halving | [M09-04](m09-practice/04-debugging-and-incidents/README.md) |
| **Release** | One version of the software, installed and never changed afterwards; also the moment users get it | [M10-01](m10-operations/01-deploying-what-an-agent-built/README.md) |
| **Rollback** | Going back to the version that was live before, by a switch and not by a rebuild | [M10-01](m10-operations/01-deploying-what-an-agent-built/README.md) |
| **Readiness check** | A question to a starting program: can you serve users now, and which version are you? | [M10-01](m10-operations/01-deploying-what-an-agent-built/README.md) |
| **Feature flag** | A switch for new behaviour, with an owner and an end date | [M10-02](m10-operations/02-releases-you-can-undo/README.md) |
| **Expand and contract** | Changing a database in steps so that old and new code both work; the last step cannot be undone | [M10-02](m10-operations/02-releases-you-can-undo/README.md) |
| **Runbook** | A tested page for one symptom: look first, safe actions, ask first, who is next | [M10-03](m10-operations/03-code-you-can-operate/README.md) |
| **Operability** | How easily people can see what a running program does, and act on it | [M10-03](m10-operations/03-code-you-can-operate/README.md) |
| **AIOps** | AI that helps to run systems: explain, propose, and act inside firm limits | [M10-04](m10-operations/04-an-agent-on-call/README.md) |
| **LLMOps** | Running a product that contains a language model (see the AI Engineering course) | [M10-04](m10-operations/04-an-agent-on-call/README.md) |
| **Semantic versioning** | `MAJOR.MINOR.PATCH`: a promise about what an update may break | [M10-05](m10-operations/05-maintenance-with-agents/README.md) |
| **Tally** | The small expense-splitting library and CLI used in most labs | [M03-02](m03-setup/02-the-same-task-twice/README.md) |
