---
name: Select tests per change with a learned failure score
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Score each (change, dependent test) pair for failure probability with gradient-boosted trees on change and test-history features; run tests above a cutoff calibrated to one recall target, plus the top-N per change.

## Sources
- notes/items/arxiv-org-abs-1810-05286.md: Facebook's predictive test selection, Section IV; no code released; the note judges a learned model too data-hungry at small scale

## History
- 2026-11-16 b32: created from Predictive Test Selection
