---
name: A benchmark's grader failed correct answers found only after release
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A code benchmark's errata list about 12 problems accepting multiple correct outputs, 2 interactive problems and 4 erroneous tests; the grader still marks correct answers to these wrong, and users reported them after release.

## Sources
- notes/items/gh-livecodebench-livecodebench.md: LiveCodeBench ERRATA.md

## History
- 2026-11-17 b77: created from LiveCodeBench
