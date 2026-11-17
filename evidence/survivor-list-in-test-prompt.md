---
name: Feed surviving mutants back to the test generator each round
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
After each mutation run, give the test generator a deterministic list of surviving mutants (operator, line, mutated statement); add the new passing tests to the suite and rerun, for a fixed number of rounds.

## Sources
- notes/items/arxiv-org-abs-2506-02954.md: MutGen parsePITestReport.py and iterrun.sh, four rounds

## History
- 2026-11-16 b50: created from MutGen
