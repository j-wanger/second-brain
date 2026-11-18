---
name: Report results per band of a model-free task difficulty score
kind: technique
attached_to:
  - {to: no-weighted-composite-score, as: technique}
---
Give each eval task a deterministic, model-free difficulty score from static features of its fix and repository, such as lines changed, hunk count and hunk spread, and report results per difficulty band.

## Sources
- notes/items/arxiv-org-abs-2608-18280.md: the authors' aim; needs the gold patch, so it fits grading and benchmark design, not run-time routing

## History
- 2026-11-17 b79: created from the issue-resolution difficulty paper
- 2026-11-17 f-b79: AUCs from fix-structure-predicted-task-success folded in (verifier b79, log 12173: they fit grading and benchmark design)
- 2026-11-17 b122: Sources line from the diffmodel-esem replication package note
- 2026-11-17 f-b122: verifier b122 (log 17001): diffmodel replication-package Sources line removed; the paper note already backs the banding technique
- 2026-11-17 f-b122: verifier b122 (log 16999): the paper note's AUC line (0.846, 0.839, 0.599) moved to the finding static-fix-features-predicted-agent-success, per the owner ruling of 2026-11-17 that a technique's Sources line carries no numbers
