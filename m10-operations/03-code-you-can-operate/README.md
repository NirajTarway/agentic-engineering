# M10-03 Code you can operate: logs, signals and a runbook that works

| | |
|---|---|
| **Objectives** | ask for operability in the spec, not after the first outage; give every request one structured log event without personal data; answer "what is broken, since when, for whom" from the logs; write a runbook whose commands have been run |
| **Prerequisites** | [M10-01](../01-deploying-what-an-agent-built/README.md), [M05-01](../../m05-spec-context/01-writing-specs-and-acceptance-criteria/README.md), [M06-07](../../m06-harnesses-loops/07-reviewing-agent-work/README.md) |
| **Time** | about 90 minutes |
| **Tools** | Python 3.11+, an agent tool of your choice (the lab also works without one) |

## Why it matters

"Is the export broken for everyone, or only for me?" If the answer needs a new release with more print lines, the software cannot be operated. Agents make this gap larger. They write code that satisfies the tests you gave them, and hardly anybody writes a test that says "when this fails at night, a tired person must find out why". Worse, agents like to be helpful to the *caller*: they catch every error and return something that looks fine.

## Intuition

A car has a dashboard, a warning light and a manual in the glove box. None of them makes the car drive. All of them were designed before the car was sold. Nobody drills a hole into the bonnet on the motorway to see whether the oil is low.

### The picture

From one honest event per request to an action that a tired person can take.

```mermaid
flowchart LR
  R["Request"] --> E["One event: id, route, status, ms, error type, release"]
  E --> Q["Questions: what, since when, for whom"]
  Q --> A{"Do users feel it?"}
  A -->|yes| P["Alert, with a link to the runbook"]
  A -->|no| D["Dashboard or ticket"]
  P --> B["Runbook: look first, safe actions, ask first"]
  B --> F["Fix, and a better signal next time"]
```

## Concepts

1. **Operability is a requirement.** Put it into the spec as acceptance criteria that a test can check: "Every request writes exactly one event with id, route, status, duration, error type and release." "An unexpected error returns 500 and is visible in the log." "No event contains an e-mail address."
2. **One structured event per request.** A line of JSON can be counted and filtered. Five friendly sentences cannot. Give each request an id, put it into the event and into the error message for the user. Then a screenshot leads you to the line.
3. **What stays out.** Personal data, message contents, keys, tokens. Logs are copied, kept for months and read by many people, and in this course also by agents.
4. **Swallowed errors.** `except Exception: return {}` turns a crash into a wrong answer with status 200. It is the first thing to look for when you review agent-written code. Expected errors (an unknown group) get their own status; unexpected ones must be loud in the log and quiet towards the user.
5. **The release in every event.** Most incidents start with a change. "Errors by release" is often the whole investigation.
6. **Alert on what users feel**, not on every oddity. How to set thresholds with SLOs and burn rates is in [AI Engineering E09-04](https://github.com/NirajTarway/ai-engineering/tree/main/e09-deploy-operate-maintain/04-slos-alerts-and-error-budgets).
7. **A runbook** is a page for one symptom: what users feel, where to look first (commands to copy), what you may do at once, what you must ask, who is next. **Untested runbooks are wrong.** Commands change, files move. In this lab, the check runs yours.

## Walkthrough (an example)

Support writes: "The average is missing for some groups."

1. Mia opens the service an agent wrote last month. Status codes are all 200. The log says `got request from ana@mail.example`, a line that should never have existed, and nothing about errors.
2. She finds `except Exception: return 200, {}`. The program has been failing politely for weeks.
3. She adds three acceptance criteria to the spec and lets the agent change `handle`. In the review she asks for one event per request, checks that the address is gone, and that a division by zero is now a 500.
4. With the new events in place, the next incident takes five minutes: 400 requests, 24 errors (0.06), all on `/average`, all in release `2.4.0`, none in `2.3.1`. The first error comes one minute after that release went live.
5. The runbook says: "Errors in one release only: roll back, no need to ask." She does, and looks for the cause in the morning.

## In your tool

Nothing here is tool-specific. If your agent can run commands, give it `logtool.py` as its way to look at logs: a small, read-only tool with short output is cheaper and safer than pasting a log file into the conversation (M07-04). How Claude Code, Cursor or VS Code connect to log systems was **not checked**.

## Common mistakes

1. **`except Exception` that returns something harmless-looking.**
2. **Logging whole requests** "for debugging", with addresses and tokens in them.
3. **Free text** that no program can count.
4. **Twenty log lines per request and no id** to connect them.
5. **An alert without a runbook**, or a runbook nobody has followed.
6. **Asking the agent to "add logging"** without saying which question the log must answer.

<details>
<summary>Optional deep dive: logs, metrics and traces</summary>

Logs are events. Metrics are numbers over time (requests per minute, p95), cheap to keep for years. Traces connect the steps of one request through several services. A structured event per request gives you a good part of all three: count events to get metrics, and carry the id through every service to get a simple trace. [OpenTelemetry](https://opentelemetry.io/docs/concepts/signals/) is the common open standard; use it when you have more than a handful of services, instead of inventing a format.

</details>

## Summary and key takeaways

- Operability goes into the **spec**, as criteria a test can check.
- **One structured event per request**, with id and release, without personal data.
- Unexpected errors are **loud in the log, quiet to the user**, never swallowed.
- A runbook is code: **run it** before you need it.

## Further reading

- [Google SRE Book: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/)
- [The Twelve-Factor App: Logs](https://12factor.net/logs)
- [OpenTelemetry: Signals](https://opentelemetry.io/docs/concepts/signals/)

## Navigation

Previous: [M10-02 Releases you can undo](../02-releases-you-can-undo/README.md) · Module: [M10](../README.md) · Next: [M10-04 An agent on call](../04-an-agent-on-call/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M10](../../study/interview/m10.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->
