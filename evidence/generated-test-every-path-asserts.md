---
name: A generated test may not skip, return early or fall back
kind: technique
attached_to:
  - {to: obligations-before-prohibitions, as: technique}
---
Tell a test generator that its test must fail on the before code and must not include early returns, skip conditions or fallback paths; every path must reach an assertion, so the test cannot pass silently.

## Sources
- sources/repos/c-CRAB-Benchmark__dataset.md: pipeline/test_generator.py prompt rule 11; unmeasured

## History
- 2026-11-17 b117: created from the c-CRAB dataset repo
