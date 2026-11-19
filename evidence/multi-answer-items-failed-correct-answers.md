---
name: A benchmark's grader failed correct answers found only after release
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
A code benchmark's errata list about 12 problems accepting multiple correct outputs, 2 interactive problems and 4 erroneous tests; the grader still marks correct answers to these wrong, and users reported them after release.

## Sources
- notes/items/gh-livecodebench-livecodebench.md: LiveCodeBench ERRATA.md
- sources/repos/LiveCodeBench__LiveCodeBench.md: second study of the repo: ERRATA.md; the maintainers say no model solves these problems, so comparisons are unaffected

## History
- 2026-11-17 b77: created from LiveCodeBench
- 2026-11-17 b98: Sources line from a second LiveCodeBench repo study
- 2026-11-19 b169: moved from check-the-scoring-instrument to measure-checker-on-a-panel (consolidation): the grader rejects valid alternative outputs, the over-specified side of a checker
