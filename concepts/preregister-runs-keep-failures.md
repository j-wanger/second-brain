---
name: Record every attempt before it runs, failures included
aliases: [run manifest first, append-only run ledger, no silent retries]
kind: process
parent: null
io: {input: "a set of benchmark or experiment runs", operation: "write the manifest before admission; log skipped, timed-out and infra-failed attempts; audit winning trajectories for shortcuts", output: "a result set that cannot be cherry-picked"}
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "keeping reported scores from silent selection", conditions: null, evidence: "Ouroboros run hygiene; a trajectory audit removed one reward-hacked Terminal-Bench trial", cost: "a ledger and an audit pass"}
relations:
  - {to: small-gaps-need-intervals, type: supports, why: "a dropped failed run shifts a score more than run noise"}
  - {to: append-only-memory, type: borrows_from, why: "the ledger adds and never rewrites"}
---
Write down every run before it starts and keep each outcome, including skips, timeouts and infrastructure failures, then audit the wins for shortcuts. A score from runs chosen afterwards cannot be trusted.

## Implementations
- notes/items/arxiv-org-abs-2608-08311.md: Ouroboros writes a run manifest before admission, keeps append-only ledgers of failed attempts, and audits trajectories

## History
- 2026-11-15 b3: created from Ouroboros
