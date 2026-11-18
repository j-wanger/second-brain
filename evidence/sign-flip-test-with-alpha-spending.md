---
name: Accept a change by a paired sign-flip test with alpha spent per look
kind: technique
attached_to:
  - {to: sequential-test-trades-samples, as: technique}
---
Accept a change only by a paired sign-flip test on a primary metric and loss bounds fixed before any run, spending alpha 0.05 / (t (t + 1)) at look t so repeated decisions stay within 0.05.

## Sources
- sources/repos/openqodex__openqodex.md: benchmark/loop/decide.mjs and docs/benchmark.md; the authors reject a bootstrap since it calls a change carried by a few cases significant (unmeasured)

## History
- 2026-11-18 b147: created from the OpenQodex repo study
