---
name: A runner defect made most invalid verifier tests
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A frozen test runner called every test function without arguments, so parametrized tests failed on every program, the reference included: 282 of 323 invalid verifier tests came from this, found only after the runs.

## Sources
- sources/repos/besionisrael__assure-harness.md: study/PROTOCOL.md deviation log; one campaign; counterexample rounds during the runs cannot be replayed

## History
- 2026-11-17 b116: created from the assure-harness repo note
