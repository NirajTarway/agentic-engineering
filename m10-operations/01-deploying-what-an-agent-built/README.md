# M10-01 Deploying what an agent built: release, check, switch, go back

| | |
|---|---|
| **Objectives** | separate build, deploy and release; install a version next to the old one and switch only when it has proved itself; roll back with one command; decide what an agent may do in a deployment and what it may not |
| **Prerequisites** | [M06-05](../../m06-harnesses-loops/05-ci-gates/README.md), [M07-07](../../m07-orchestration/07-human-approval-checkpoints/README.md), [M09-02](../../m09-practice/02-greenfield-service/README.md) |
| **Time** | about 90 to 120 minutes |
| **Tools** | Python 3.11+, an agent tool of your choice (the lab also works without one) |

## Why it matters

In M09-02 you tagged a release. A tag helps nobody until the software runs somewhere and people use it. An agent can write a deployment script in a minute, and it will usually work on a good day. Deployments are judged on bad days: the new version does not start, or it starts and is wrong, or it is the wrong version. Then two things count: did users notice, and how fast can you go back?

## Intuition

Think of changing a stage set between two scenes. The new set is built **beside** the old one, checked with the lights off, and only then turned towards the audience. If something is broken, the old set is still standing. A bad crew takes the old set apart first and hopes.

### The picture

The old version keeps serving until the new one has proved itself.

```mermaid
flowchart LR
  B["Build: one fixed set of files"] --> I["Install next to the old version"]
  I --> H{"Starts, ready, right version?"}
  H -->|no| K["Keep the old one; read the reason"]
  H -->|yes| P{"Person approves?"}
  P -->|yes| S["Switch the pointer"]
  P -->|no| K
  S --> W["Watch"]
  W -->|"something is wrong"| R["Roll back: switch the pointer again"]
```

## Concepts

1. **Build, deploy, release are three things.** *Build*: produce one fixed set of files with a version number. *Deploy*: put those files where they will run. *Release*: let users reach them. Keeping them apart lets you check a deployed version before anybody depends on it.
2. **Build once.** The files you tested are the files you deploy. Building again for production gives you software that nobody tested.
3. **Side by side, with one pointer.** Each version has its own folder. A tiny file (or a link, or a load balancer setting) says which one is live. Switching changes the pointer only, so going back is as fast as going forward. Never overwrite an installed version: a fix gets a new number.
4. **Health check with a version.** "It answers 200" is not enough. Ask the running program which version it is. Otherwise a deployment that silently kept the old files looks perfect.
5. **Configuration stays outside.** Settings and secrets come from the environment, not from the build. The same build can then run in test and in production, and there is no key in the files an agent reads.
6. **Containers** do the same with an image instead of a folder: built once, tagged, started next to the old one. To learn Docker itself: [Docker basics](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/04-docker-basics) ([being written; read this until then](../../WHILE_YOU_WAIT.md#docker)).

**What the agent may do.** It may write the script, run it against a test folder, read the failure and propose a fix. It should not hold production credentials, approve its own deployment or "try again" on the live system. The person decides when users get the new version (M07-07), and the pipeline, not the agent, has the rights to do it.

## Walkthrough (an example)

Hana has five builds of a small service that an agent prepared over a week.

1. `1.0.0` starts, reports `1.0.0` and goes live. `1.1.0` too.
2. `1.2.0` starts but never becomes ready. The script answers `not ready after 3 seconds`, and `1.1.0` is still live. Hana asks the agent what changed. (Example answer: "The new version needs TALLY_REGION; I added it to my local settings only.") A new setting is part of the release, so she adds "list new settings" to the task card template.
3. `1.3.0` stops at once with an exit code. Still `1.1.0`.
4. `1.4.0` starts, is ready, and reports version `1.1.0`: the agent forgot to change the number. A plain "200 OK" check would have passed. Hana does not care how small the mistake is: she cannot know **which** code she is looking at, so it does not go live.
5. Later a customer finds a problem in `1.1.0`. Hana rolls back to `1.0.0` with one command. She runs it again by accident, and the script says there is nothing to go back to. It does not jump forward to the bad version.

## In your tool

Nothing in this lab is tool-specific. For a pipeline on GitHub: *environments* can demand **required reviewers** before a job runs, and secrets can belong to one environment so that other jobs cannot read them ([GitHub Docs: Deployments and environments](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments), checked on 2026-12-26). The same page says that on the Free, Pro and Team plans required reviewers work for public repositories only, and that you can stop people from approving their own deployment. How Claude Code, Cursor or VS Code run deployments was **not checked**; whichever you use, keep production credentials out of its environment.

## Common mistakes

1. **Stopping the old version first** and finding out afterwards that the new one does not start.
2. **A health check that only wants a 200.**
3. **Overwriting a version** ("just a small fix in 1.2.0"): now two different programs have one number.
4. **A rollback that nobody has ever tried.**
5. **Giving the agent the production key** so that it can "finish the job".
6. **A new setting that exists only on the agent's machine.**

<details>
<summary>Optional deep dive: what a file pointer cannot do</summary>

The lab checks a version on a spare port, switches a pointer, and stops there. In a real system something has to read the pointer: a process manager that restarts the service, or a load balancer that sends traffic to the new copies while the old ones finish their requests. Real platforms also shift traffic in small steps and watch error rates before continuing. The arithmetic of that ("how many requests before I may trust it?") is in [AI Engineering E09-02](https://github.com/NirajTarway/ai-engineering/tree/main/e09-deploy-operate-maintain/02-safe-rollouts).

</details>

## Summary and key takeaways

- **Build once, install beside, check, switch.** The old version serves until the new one has proved itself.
- A health check must confirm the **version**.
- **Rollback is a switch**, and it has been tried.
- The agent prepares; a person approves; the pipeline holds the credentials.

## Further reading

- [Martin Fowler: Blue Green Deployment](https://martinfowler.com/bliki/BlueGreenDeployment.html)
- [The Twelve-Factor App: Config](https://12factor.net/config)
- [AI Odyssey: Docker basics](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/04-docker-basics) ([being written; read this until then](../../WHILE_YOU_WAIT.md#docker))

## Navigation

Previous: [M09-04 Debugging and incidents](../../m09-practice/04-debugging-and-incidents/README.md) · Module: [M10](../README.md) · Next: [M10-02 Releases you can undo](../02-releases-you-can-undo/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M10](../../study/interview/m10.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->
