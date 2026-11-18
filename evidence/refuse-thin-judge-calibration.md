---
name: Refuse to report a judge calibration from too little data
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Emit a model curator's calibration profile only when the holdout has at least 100 tasks from at least 3 repositories and two curators correlate at 0.6 or more; otherwise refuse rather than report a number.

## Sources
- sources/repos/sjarmak__codeprobe.md: src/codeprobe/calibration/gate.py and docs/CALIBRATION.md, which calls the failure mode calibration theatre (unmeasured)

## History
- 2026-11-18 b155: created from the codeprobe repo study
