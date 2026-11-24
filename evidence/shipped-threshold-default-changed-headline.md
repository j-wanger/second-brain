---
name: A shipped analysis default silently changed a headline violation rate
kind: finding
attached_to:
  - {to: state-the-score-definition, as: evidence+}
---
Computed at the shipped default threshold (adherence below 3) instead of the paper's, one model's knows-but-violates rate read 56.1% instead of 98.8% and four of five models read 0.0; keying on constraint recall moved another from 18.4% to 21.1%.

## Sources
- sources/repos/kruthof__driftbench.md: docs/swe_pilot_recovered and CHANGELOG; a defect in the repo's own analysis code, default since corrected to 4 and documented

## History
- 2026-11-23 b179: created from DriftBench note item 16 (measurement lens)
