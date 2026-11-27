---
name: "Score useful continuation and its cost after a handoff"
aliases: [handoff debt, resumption cost, rediscovery cost]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: share-full-traces-between-agents, type: supports, why: "measuring resumption cost is how the value of passing a predecessor's trace shows up"}
  - {to: "cost-beside-accuracy", type: "borrows_from", why: "reports continuity cost, such as successor work and rediscovery, beside task outcomes"}
---
When work is paused or handed over, judge whether it finishes correctly or stops appropriately, keeping useful progress and constraints and correcting earlier mistakes, and count rediscovery and handoff cost. Compare uninterrupted runs where that answers the claim.

## Implementations
- notes/items/arxiv-org-abs-2606-02875.md: Handoff Debt freezes the repo at handoff points in 75 SWE-bench tasks and measures a successor's solve rate, events and prompt tokens under four handoff views

## History
- 2026-11-16 b51: created from Handoff Debt; no idea covered scoring an agent on resuming interrupted work
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/9 (sources/owner/2026-11-27-walkthrough-evaluation-9-recovery-and-handoff.md; review/evaluation-9-idea-rewordings-2026-11-27.md); relation why (to cost-beside-accuracy) revised per evaluation/9 (sources/owner/2026-11-27-walkthrough-evaluation-9-recovery-and-handoff.md; review/evaluation-9-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
