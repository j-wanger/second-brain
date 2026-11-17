---
name: Keep the flagged items as a paired control split
kind: technique
attached_to:
  - {to: benchmark-contamination, as: technique}
---
To measure what contamination adds, release a decontaminated set beside a superset control that keeps the items flagged as possibly leaked, and compare scores between the two.

## Sources
- notes/items/arxiv-org-abs-2508-00408.md: ULT (3,909 tasks) beside PLT (18,169 tasks) that keeps flagged functions; the flag is a name-match search, which the authors admit cannot prove absence

## History
- 2026-11-17 b79: created from the ULT benchmark paper
