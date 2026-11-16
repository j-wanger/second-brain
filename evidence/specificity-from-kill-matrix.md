---
name: Score a suite's specificity as tests failed per killed mutant
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
From the kill matrix, count how many tests fail per killed mutant: one or two is a sharp diagnosis, most of the suite a vague one. Report the median and spread.

## Sources
- notes/items/testdesiderata-com.md: the note author's proposal for Beck's "specific" property; not measured
- notes/items/gh-eth-sri-testsuitebench.md: mutant selection keeps candidates killed by their target test, ideally only it (73% killed by exactly one reference test), and flags any test killing over 50% of mutants as dominant

## History
- 2026-11-16 b10: created from Test Desiderata
- 2026-11-16 b27: Sources line from TestSuiteBench
