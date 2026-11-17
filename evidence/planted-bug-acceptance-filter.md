---
name: Deterministic acceptance filter for planted bugs
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Drop a generated bug if it is a duplicate, does not parse, equals the input, passes all tests, or falls below a similarity floor to the original; comparing each side's sorted characters rejects mere reorders such as a+b to b+a.

## Sources
- notes/items/arxiv-org-abs-2606-29088.md: MegaBugFix Sec. 3.1 and 3.4; the thresholds are untested by the authors' admission

## History
- 2026-11-17 b70: created from MegaBugFix
