---
name: "Mutants on covered but unmutated lines raised detection"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
A model mutator piled mutants on a few lines; adding mutants on lines tests covered but no mutant touched raised detection from 7/12 to 11/12 Python issues.

## Sources
- notes/items/arxiv-org-abs-2602-08146.md: Sec 5.4, 12 SWE-Rebench issues

## History
- 2026-11-16 b55: created, from the AdverTest paper note
