---
name: Select tests per change with a learned failure score
status: dropped
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Score each (change, dependent test) pair for failure probability with gradient-boosted trees on change and test-history features; run tests above a cutoff calibrated to one recall target, plus the top-N per change.

## Sources
- notes/items/arxiv-org-abs-1810-05286.md: Facebook's predictive test selection, Section IV; no code released; the note judges a learned model too data-hungry at small scale

## History
- 2026-11-16 b32: created from Predictive Test Selection
- 2026-11-16 f-b32: dropped (verifier b32, log 4258): a learned test selector is not a way to report cost beside accuracy; no idea covers selecting checks per change
