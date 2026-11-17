---
name: Adopt a new policy on misses first, then cost
kind: technique
attached_to:
  - {to: evaluate-some-of-what-the-filter-skips, as: technique}
---
Adopt a challenger filter policy lexicographically on realised consequences: fewer missed new-best candidates first, then fewer full evaluations, then fewer partial ones; a tie keeps the incumbent.

## Sources
- notes/items/arxiv-org-abs-2610-12086.md: EvoAlloc Sec. 4.2; Table 8 reports that adoptions were driven by lower cost, not by fewer misses

## History
- 2026-11-17 b77: created from EvoAlloc
