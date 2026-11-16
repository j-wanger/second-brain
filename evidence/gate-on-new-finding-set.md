---
name: Gate on the set of new findings, not a score
kind: technique
attached_to:
  - {to: no-weighted-composite-score, as: technique}
---
Gate a change on which findings are new against the baseline, not on an aggregate quality score. A score hides which finding is new, and misleads when a scan of touched files is compared with a whole-project baseline (inferred).

## Sources
- notes/items/gh-scanaislop-aislop.md: the stop gate compares a scoped score with a whole-project baseline score; inferred from reading

## History
- 2026-11-16 b38: created from aislop
