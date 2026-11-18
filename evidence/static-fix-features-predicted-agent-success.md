---
name: "Static fix and repository features predicted agent success; issue-text statistics barely did"
kind: finding
attached_to:
  - {to: understanding-not-editing-limits-agents, as: evidence-}
---
Predicting whether one agent solved a task, gold-patch features alone reached test AUC 0.8462644231438646, while 27 static issue-text statistics reached 0.5989815850642412; repository features did nearly as well as patch features.

## Sources
- sources/repos/ebtesam25__diffmodel-esem.md: results tables of the replication package; one agent and scaffold, one seed, task-level split across 1,553 repos so repo leakage is possible; gold-patch features are unseen before a run
- notes/items/arxiv-org-abs-2608-18280.md: patch features alone reached AUC 0.846 and repo features 0.839 for whether one agent solved a task, issue-text features 0.599; split by task, so the repo-only AUC is probably inflated (note's inference)

## History
- 2026-11-17 b122: created from the diffmodel-esem replication package note; the earlier fix-structure-predicted-task-success was dropped for its attachment, not its numbers
- 2026-11-17 f-b122: Sources line from the paper note, moved from static-difficulty-bands (verifier b122, log 16999; owner ruling 2026-11-17), so the study's AUCs are held once
