---
name: Failure was predictable from a run prefix where success was not
kind: finding
attached_to:
  - {to: early-stop-pays-above-break-even, as: evidence+}
---
A failure head predicting run outcome from prefixes reached 89 to 99% precision on every benchmark; a success head reached 88 to 94% only where reference solutions existed, and the two heads almost never fired on one run.

## Sources
- sources/repos/inphotoo__earlyeval.md: README; success-head numbers on reference-free benchmarks not given, so those rank with the failure head alone

## History
- 2026-11-17 b132: created from the EarlyEval repository
