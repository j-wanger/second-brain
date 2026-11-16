---
name: Compare cost as a geometric mean of per-task ratios
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Compare two arms' cost as the geometric mean of per-task cost ratios, priced with one fixed API price list, with bootstrap intervals over task means.

## Sources
- notes/items/harnesstax-github-io.md: HarnessTax post statistics; 10,000 bootstrap resamples of task means

## History
- 2026-11-16 b32: created from HarnessTax
