---
name: Label each planted bug by construct and report kills per label
kind: technique
attached_to:
  - {to: no-weighted-composite-score, as: technique}
---
Tag each planted bug once with a construct label (null, empty, negative or zero, bound, catch path, default branch, return field, exception type) and report kills per label beside the total.

## Sources
- notes/items/arxiv-org-abs-2610-32548.md: the note's proposal from ObligBench's construct profile (unmeasured); small per-label counts make it a diagnosis aid, not a selection signal

## History
- 2026-11-16 b56: created from ObligBench
