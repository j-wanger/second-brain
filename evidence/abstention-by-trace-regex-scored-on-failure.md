---
name: "Detect abstention in traces and score it against failure"
kind: technique
attached_to:
  - {to: abstain-when-unsupported, as: technique}
---
Detect abstention after the run with patterns over the trace (inability, uncertainty, clarification requests) and score it by precision, how often an abstention precedes failure, and recall, how often a failure was preceded by abstention.

## Sources
- sources/repos/princeton-pli__hal-harness.md: reliability_eval/metrics/abstention.py INABILITY_PATTERNS and the README metric table; lexical, unmeasured

## History
- 2026-11-18 b149: created from the HAL harness repo study
