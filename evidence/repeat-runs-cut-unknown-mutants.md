---
name: Repeating and isolating tests cut unknown mutant outcomes
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Flaky tests corrupt mutation scores: repeating and isolating tests in the mutant-kill run cut mutants with unknown status by 79%.

## Sources
- notes/items/doi-org-10-1145-3476105.md: a 2021 flaky-test survey, Sec. 6.1.3

## History
- 2026-11-16 b35: created from the flaky-test survey
