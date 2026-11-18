---
name: Failure was predictable from a run prefix where success was not
status: dropped
kind: finding
attached_to:
  - {to: early-stop-pays-above-break-even, as: evidence+}
---
A failure head predicting run outcome from prefixes reached 89 to 99% precision on every benchmark; a success head reached 88 to 94% only where reference solutions existed, and the two heads almost never fired on one run.

## Sources
- sources/repos/inphotoo__earlyeval.md: README; success-head numbers on reference-free benchmarks not given, so those rank with the failure head alone

## History
- 2026-11-17 b132: created from the EarlyEval repository
- 2026-11-18 f-b132: dropped (verifier b132, log 18257): its core claim duplicates behavior-features-carry-outcome-signal, which already states from the paper of the same study that the success head was weak without reference features; precision ranges not added
