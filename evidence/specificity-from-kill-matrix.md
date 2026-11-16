---
name: Score a suite's specificity as tests failed per killed mutant
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
From the kill matrix, count how many tests fail per killed mutant: one or two is a sharp diagnosis, most of the suite a vague one. Report the median and spread.

## Sources
- notes/items/testdesiderata-com.md: the note author's proposal for Beck's "specific" property; not measured

## History
- 2026-11-16 b10: created from Test Desiderata
