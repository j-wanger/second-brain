---
name: Per-site findings let a defect class return one site per round
kind: finding
attached_to:
  - {to: fix-the-class-at-a-shared-point, as: evidence+}
---
When a reviewer reported one site of a violated invariant per finding, the fixer closed that site and the class was rediscovered one site per round in 58-65% of rereviews; one audited incident reached ten rounds.

## Sources
- sources/repos/kunchenguid__no-mistakes.md: review.go code comment over the audited runs; run count, models and audit method not given

## History
- 2026-11-18 b136: created from the no-mistakes repo study
