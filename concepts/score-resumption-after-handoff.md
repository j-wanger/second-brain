---
name: Score what a successor agent must rediscover
aliases: [handoff debt, resumption cost, rediscovery cost]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: share-full-traces-between-agents, type: supports, why: "measuring resumption cost is how the value of passing a predecessor's trace shows up"}
  - {to: cost-beside-accuracy, type: borrows_from, why: "reports a cost, the successor's events and tokens, beside the solve rate"}
---
Score how much a successor agent must rediscover when it takes over a half-done task, beside the solve rate of uninterrupted runs. Real work is paused and handed over, and that cost is invisible to single-run scores.

## Implementations
- notes/items/arxiv-org-abs-2606-02875.md: Handoff Debt freezes the repo at handoff points in 75 SWE-bench tasks and measures a successor's solve rate, events and prompt tokens under four handoff views

## History
- 2026-11-16 b51: created from Handoff Debt; no idea covered scoring an agent on resuming interrupted work
