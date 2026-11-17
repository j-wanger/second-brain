---
name: An event payload is frozen at trigger time
aliases: [stale trigger snapshot]
kind: finding
attached_to:
  - {to: bind-check-to-hash, as: evidence+}
---
A CI job filtering on its triggering event's payload missed state created just before it ran: opening runs carried no stack although the stack existed 2 s before the job started, so the filter missed every first run.

## Sources
- notes/items/gh-bretfisher-agent-concurrency.md: live test of a job condition on github.event in a PR-stack workflow
- sources/repos/BretFisher__agent-concurrency.md: docs/stack-tests.md, one live opening run; waiting for runner startup did not refresh the event data

## History
- 2026-11-16 b8: created from agent-concurrency
- 2026-11-17 b90: Sources line from the agent-concurrency repo
