---
name: A judge replacing benchmark verifiers erred toward rejecting successes
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
A model judge standing in for three benchmarks' verifiers agreed with them at kappa above 0.7 and with itself across five calls above 0.8; precision beat recall on every benchmark, so it rejected some successes rather than pass failures.

## Sources
- sources/repos/illuin-tech__daedalus.md: blog tables.ts; 168, 40 and 70 trajectories per benchmark

## History
- 2026-11-17 b132: created from the DAEDALUS repository
