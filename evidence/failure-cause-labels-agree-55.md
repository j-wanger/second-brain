---
name: Two model judges agreed on a failure's root-cause tag only about half the time
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Two model judges labelling the root cause of the same 275 agent failures agreed on the tag 55% of the time (kappa 0.47) and on the coarse class 62%, so model failure labels are indicative, not ground truth.

## Sources
- sources/repos/amazon-agi__BOBA-bench.md: failure-taxonomy census, 17 tags, earlier one-conversation protocol; the current census has one judge per stage

## History
- 2026-11-17 b113: created from the BOBA-bench repository
