---
name: Most surviving mutants on changed lines were real test gaps
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Of 52 undetected mutants on changed lines across 21 commits of five small libraries, 40 (77%) were real test gaps, with 0 wrong verdicts; in another library only 5 of 14 were.

## Sources
- sources/repos/mizchi__mutator.md: docs/benchmark.md; verdicts by hand; the other library's trial also had a setup mistake

## History
- 2026-11-18 b142: created from the mutator repo study
