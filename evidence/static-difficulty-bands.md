---
name: Report results per band of a model-free task difficulty score
kind: technique
attached_to:
  - {to: no-weighted-composite-score, as: technique}
---
Give each eval task a deterministic, model-free difficulty score from static features of its fix and repository, such as lines changed, hunk count and hunk spread, and report results per difficulty band.

## Sources
- notes/items/arxiv-org-abs-2608-18280.md: the authors' aim; needs the gold patch, so it fits grading and benchmark design, not run-time routing
- notes/items/arxiv-org-abs-2608-18280.md: patch features alone reached AUC 0.846 and repo features 0.839 for whether one agent solved a task, issue-text features 0.599; split by task, so the repo-only AUC is probably inflated (note's inference)
- sources/repos/ebtesam25__diffmodel-esem.md: the replication package's stratified SHAP script splits tasks into easy, mid and hard bands

## History
- 2026-11-17 b79: created from the issue-resolution difficulty paper
- 2026-11-17 f-b79: AUCs from fix-structure-predicted-task-success folded in (verifier b79, log 12173: they fit grading and benchmark design)
- 2026-11-17 b122: Sources line from the diffmodel-esem replication package note
