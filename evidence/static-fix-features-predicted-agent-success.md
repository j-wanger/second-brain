---
name: "Static fix and repository features predicted agent success; issue-text statistics barely did"
kind: finding
attached_to:
  - {to: understanding-not-editing-limits-agents, as: evidence-}
---
Predicting whether one agent solved a task, gold-patch features alone reached test AUC 0.8462644231438646, while 27 static issue-text statistics reached 0.5989815850642412; repository features did nearly as well as patch features.

## Sources
- sources/repos/ebtesam25__diffmodel-esem.md: results tables of the replication package; one agent and scaffold, one seed, task-level split across 1,553 repos so repo leakage is possible; gold-patch features are unseen before a run

## History
- 2026-11-17 b122: created from the diffmodel-esem replication package note; the earlier fix-structure-predicted-task-success was dropped for its attachment, not its numbers
