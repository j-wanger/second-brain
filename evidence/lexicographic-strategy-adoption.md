---
name: Adopt a new policy on misses first, then cost
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Adopt a challenger filter policy lexicographically on realised consequences: fewer missed new-best candidates first, then fewer full evaluations, then fewer partial ones; a tie keeps the incumbent.

## Sources
- notes/items/arxiv-org-abs-2610-12086.md: EvoAlloc Sec. 4.2; Table 8 reports that adoptions were driven by lower cost, not by fewer misses

## History
- 2026-11-17 b77: created from EvoAlloc
- 2026-11-17 f-b77: moved from evaluate-some-of-what-the-filter-skips to measure-checker-on-a-panel beside anchor-gated-evaluator-replacement (verifier b77, log 11821): adopting a challenger policy on realised consequences with ties to the incumbent does not carry out evaluating skipped candidates
