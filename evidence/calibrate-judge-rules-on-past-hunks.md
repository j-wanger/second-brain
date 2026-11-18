---
name: "Calibrate each judge rule on past diffs and switch off weak or noisy ones"
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Run every model-judged rule over about twenty real hunks from the repository's history. A rule whose scores never approach 0 or 1 is weak, one firing on most hunks is noisy; both are switched off until rewritten.

## Sources
- sources/repos/coldteadotai__abide.md: calibrate step; weak means max below 0.7 with median at or above 0.25, noisy a fire rate of 0.6 or more; under 5 hunks it skips (unmeasured)

## History
- 2026-11-17 b119: created from the Abide repo study
