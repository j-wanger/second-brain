---
name: Cut suites kept their proxy scores but missed real later failures
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: mixed}
  - {to: selective-repair, as: evidence+}
---
Reduced suites kept 51.9% (coverage) or 61.1% (mutants) of tests and lost only 2.2% of coverage or 2.7% of mutant kills, yet missed a fault in 9.5% to 52.2% of later failed builds.

## Sources
- notes/items/doi-org-10-1145-3213846-3213875.md: ISSTA 2018, 32 Java/Maven projects, 321 reduction points, 1,478 failed builds; assumes a passing full suite means a passing cut, ignoring flaky tests
- notes/items/doi-org-10-1145-3213846-3213875.md: coverage cuts missed about twice as often as mutant cuts (optimistic FBDL 21-26% against 10.5-13%); the four reduction algorithms were indistinguishable (p 0.12-0.99)
- conflicts with: cut-suite-kill-loss-stable-later

## History
- 2026-11-16 b11: created from the test-suite reduction study; evidence- because planted mutants understated the real-fault loss
- 2026-11-16 b35: conflicts-with line added for cut-suite-kill-loss-stable-later (FSE 2014)
- 2026-11-18 x: attached both for and against measure-checker-on-a-panel; now one mixed attachment (owner ruling: mixed type)
