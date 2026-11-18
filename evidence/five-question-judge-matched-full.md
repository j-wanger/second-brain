---
name: A five-question judge reproduced the full fourteen-question judge
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Asking only five of fourteen failure-mode questions on a newer judge version matched the full judge on the old version over 50 training traces (178 windows): Pearson r 0.983 to 0.999 and decision agreement 98% to 100% per mode.

## Sources
- sources/repos/dbreunig__pi-mast-steer.md: training traces, not held out; agreement with the original judge, not accuracy on the target sessions; one trailing window against the original's max over windows

## History
- 2026-11-17 b121: created from the pi-mast-steer repo study
