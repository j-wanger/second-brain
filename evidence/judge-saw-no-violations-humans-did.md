---
name: A structured judge marked no constraint violated where humans marked some
status: dropped
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
On 486 constraint items labelled by both, blind human raters marked 5.6% violated and a structured model judge 0 of 486.

## Sources
- sources/repos/kruthof__driftbench.md: dataset card; raters did not see the model's closing constraint checklist while the judge did

## History
- 2026-11-18 b136: created from the DriftBench repo study
- 2026-11-18 f-b136: dropped (verifier b136, log 18696): judge-missed-most-human-flags already holds the same 486-item audit; the violation-only cut moved there as a Sources line
