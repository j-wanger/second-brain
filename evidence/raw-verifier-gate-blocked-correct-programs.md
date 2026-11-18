---
name: Raw verifier evidence as a gate blocked correct programs
status: dropped
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
With every final program correct, using raw verifier failures as a release gate blocked 13 and 14 of 15 for two independent verifiers and 0 for self-validation; with false oracles removed, one blocked 2 of 15.

## Sources
- sources/repos/besionisrael__assure-harness.md: analysis/summary.md RQ4, 15 units, exploratory; no true positives were possible

## History
- 2026-11-17 b116: created from the assure-harness repo note
- 2026-11-17 f-b116: dropped (verifier b116: harness-defect-and-raw-test-gate already states the same raw-gate result from the same study); repo line moved there
