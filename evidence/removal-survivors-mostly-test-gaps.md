---
name: Code flagged as removable by surviving mutants was mostly test gaps
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
Of 62 surviving removal mutants flagged as possibly unnecessary code, only 8 (13%) marked code that could go and 38 (61%) were test gaps, so deleting by the list would have removed real behaviour.

## Sources
- sources/repos/mizchi__mutator.md: docs/benchmark.md; two libraries, one run each, classified by reading the code; the tool keeps them as questions, not verdicts

## History
- 2026-11-18 b142: created from the mutator repo study
