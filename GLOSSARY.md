# Glossary

Short definitions of the terms used across the course, with the lesson that teaches each.

| Term | Meaning | Lesson |
|---|---|---|
| **Agent** | A model that reads files, edits them and runs commands in a loop until it decides it is done | [M01-03](m01-introduction/03-how-a-coding-agent-works/README.md) |
| **Agentic editor** | An editor or command-line tool built around such an agent | [M00-01](m00-setup/01-choosing-an-agentic-editor/README.md) |
| **Agentic engineering** | Building software with agents while you own the spec, the checks, the review and what ships | [M01-01](m01-introduction/01-what-agentic-engineering-is/README.md) |
| **Spec** | A written statement of what to build, precise enough to check | [M02-01](m02-spec-context/01-writing-specs-and-acceptance-criteria/README.md) |
| **Acceptance criterion** | One testable sentence of a spec: given this, the system does that | [M02-01](m02-spec-context/01-writing-specs-and-acceptance-criteria/README.md) |
| **Instruction file** | A repo file (`AGENTS.md`, `CLAUDE.md` and similar) with the commands and rules an agent should follow | [M02-03](m02-spec-context/03-repo-instruction-files/README.md) |
| **Context window** | The text the model can see at once; everything it knows about your task must fit in it | [M02-04](m02-spec-context/04-context-engineering/README.md) |
| **Harness** | Everything around the agent that checks its work: tests, static checks, CI, permissions | [M03-01](m03-harnesses-loops/01-tests-as-definition-of-done/README.md) |
| **Definition of done** | The checks that must pass before work counts as finished | [M03-01](m03-harnesses-loops/01-tests-as-definition-of-done/README.md) |
| **Sandbox** | A limit on what the agent can touch, enforced by the system rather than by asking | [M03-04](m03-harnesses-loops/04-sandboxes-and-permissions/README.md) |
| **Gate** | A check that must pass before a change can merge | [M03-05](m03-harnesses-loops/05-ci-gates/README.md) |
| **Stop condition** | The rule that ends an agent loop: success, a budget, or no progress | [M03-06](m03-harnesses-loops/06-loops-and-stop-conditions/README.md) |
| **Leader and workers** | One agent plans and splits the work; others do the pieces | [M04-02](m04-orchestration/02-sub-agents-and-leader-worker/README.md) |
| **MCP** | A protocol for giving an agent extra tools and data sources | [M04-04](m04-orchestration/04-tools-and-mcp-in-practice/README.md) |
| **Worktree** | A second checkout of one repository, so parallel agents do not share files | [M04-05](m04-orchestration/05-parallel-agents-worktrees/README.md) |
| **Approval checkpoint** | A point where work stops until a human decides | [M04-07](m04-orchestration/07-human-approval-checkpoints/README.md) |
| **Prompt injection** | Text in data the agent reads that tries to give it instructions | [M05-01](m05-risk/01-security-and-prompt-injection/README.md) |
| **Comprehension debt** | Code that exists and works but that nobody on the team understands | [M05-04](m05-risk/04-understanding-code/README.md) |
| **Characterisation test** | A test that records what existing code does now, right or wrong, so changes can be seen | [M06-03](m06-practice/03-brownfield-change/README.md) |
| **Bisect** | Searching history for the commit that introduced a bug, by halving | [M06-04](m06-practice/04-debugging-and-incidents/README.md) |
| **Tally** | The small expense-splitting library and CLI used in most labs | [M00-02](m00-setup/02-the-same-task-twice/README.md) |
