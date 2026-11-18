---
name: Calibration pilots found the grader wrong where the model was right
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Three calibration pilots of a new eval produced five failures where the model was right and the grader wrong: two fixtures labelled safe that were exploitable and three rubric defects. A haiku judge missed the needed distinctions.

## Sources
- sources/repos/trailofbits__skills.md: plugins/variant-analysis/evals/README.md; seven cases; failure counts only, no rates; expect two or three pilots per new case

## History
- 2026-11-18 b160: created from the trailofbits skills repo study
