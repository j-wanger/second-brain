---
name: Report asynchronous outcomes with distinct words
aliases: [accepted and pending]
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Report each asynchronous action as accepted and pending, finished, already finished, request failed or dry run, never one word for all. One cancel took over a minute to land, so send all requests first, then report what is still pending.

## Sources
- notes/items/gh-bretfisher-agent-concurrency.md: the prune action's summary
- sources/repos/BretFisher__agent-concurrency.md: AGENTS.md forbids presenting API acceptance as proof a run stopped; prune.ts requests all cancels, then re-reads each pending outcome

## History
- 2026-11-16 b8: created from agent-concurrency
- 2026-11-17 b90: Sources line from the agent-concurrency repo
