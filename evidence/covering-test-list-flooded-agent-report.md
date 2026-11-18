---
name: An uncapped covering-test list filled most of an agent report
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
In a mutation tool's agent report, the uncapped list of tests covering each surviving mutant made up 86% of one library's output, 298 tests per gap; the report was then capped at 10 tests per mutant.

## Sources
- sources/repos/mizchi__mutator.md: docs/benchmark.md; one library, one trial

## History
- 2026-11-18 b142: created from the mutator repo study
