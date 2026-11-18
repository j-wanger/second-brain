---
name: A scorer passed null, golden and adversarial fixtures inside preset bands
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Run through the production scorer on 7 tasks, empty output averaged 0.000, the expected solution 1.000, and oracle tokens mixed with distractor noise 0.223, each inside a band set beforehand.

## Sources
- sources/repos/sjarmak__codeprobe.md: docs/qa/codeprobe_calibration_run_2026_04_30.md; synthetic fixtures, not agent runs

## History
- 2026-11-18 b155: created from the codeprobe repo study
