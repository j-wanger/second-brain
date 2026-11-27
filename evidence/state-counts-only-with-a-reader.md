---
name: "Ask who reads persisted state"
kind: technique
attached_to:
  - {to: attribute-by-run-boundary, as: technique}
---
For each state file a system writes, ask which later run or person reads it. State counts as a cross-run mechanism when read; records serving human review or recovery are kept, not cut by default.

## Sources
- notes/items/arxiv-org-abs-2611-06946.md: codebook v1.1 tightening of C2(ii); the cut rule is the note's application

## History
- 2026-11-16 b34: created from the software-factory boundary study
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
