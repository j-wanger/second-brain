---
name: One untuned prompt for every model, and a missing answer scores zero
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Give every compared model one shared, untuned prompt; parse the last JSON object naming a question; count a failed call, unusable reply, omitted question or refusal as wrong, and as a uniform distribution for calibration scores.

## Sources
- sources/repos/TianyuCodings__S1-Arena.md: render.py and docs/models.md; unmeasured

## History
- 2026-11-17 b106: created from the S1-Arena repo study
