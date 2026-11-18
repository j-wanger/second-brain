---
name: Model outside waits as tasks that block their waiters
kind: technique
attached_to:
  - {to: one-unit-per-fresh-session, as: technique}
---
Model each outside wait (a person's decision, a timer, a CI run, a PR merge) as a gate task that blocks its waiters through ordinary dependency edges, closed by a person or a check command, so agents never poll.

## Sources
- sources/repos/gastownhall__beads.md: docs/workflows/gates.md; human gates close only by bd gate resolve, the others by bd gate check; unmeasured

## History
- 2026-11-17 b127: created from the beads repo study; extends ready-list-from-dependency-graph to waits outside the agent's work
