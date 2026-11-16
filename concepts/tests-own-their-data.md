---
name: A test creates the data it asserts on
aliases: [test owns its relationship, no shared seed world]
kind: principle
parent: null
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: fork-state-per-stage, type: overlaps, why: "shared: isolate state so one failure cannot spoil another measurement; differs: this keeps each test off shared mutable data, not stages on snapshot copies"}
  - {to: build-on-what-the-workspace-holds, type: contrasts, why: "that idea reuses declared project fixtures; this one warns against a shared mutable world that other changes alter"}
---
A test that depends on a relationship creates the data it asserts on, and changes to shared seed data ship with the change that needs them. Otherwise a failure reports that a shared world drifted, not which change broke what.

## Implementations
- notes/items/christophermeiklejohn-com-ai-zabriskie-agents-reliability-testing-2026-06-10-the.md: agent-written PRs failed CI together because every e2e spec shared one global seed world built in unrelated sessions; the fix made each test own the relationships it asserts on

## History
- 2026-11-16 b11: created from The Test Suite Was the Incident; partial overlap with fork-state-per-stage
- 2026-11-16 b14: filters-carry-inline-tests (technique) attached from rtk; statement unchanged
- 2026-11-16 b24: take-launches-out-of-timed-window (technique) attached from Szorc's Surprisingly Slow; statement unchanged
