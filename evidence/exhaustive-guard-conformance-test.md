---
name: Test a guard over every action combination, with negative controls
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
  - {to: zero-count-bounds-the-rate, as: technique}
---
Try every combination of action fields against the guard, run negative controls (no guard, one rule removed) that must show failures, and report zero failures as a one-sided 95% Clopper-Pearson bound.

## Sources
- notes/items/arxiv-org-abs-2611-01043.md: zero unsafe of 58,832 purchasing and 124,372 data-access proposals; 0.88% per episode at 340

## History
- 2026-11-16 b43: created from Dependable Agents Need Hard and Fuzzy Rules
