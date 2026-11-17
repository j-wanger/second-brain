---
name: Many mutant kills come from crashes, not assertions
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence-}
---
Across 45,564 killed mutants, 45% were killed by implicit checks, mostly null-pointer exceptions, and a suite with every assert removed still killed 54% of what the full suite killed. Kill counts partly measure test inputs, not checks.

## Sources
- notes/items/st-cs-uni-saarland-de-publications-files-schuler-stvr-2013-pdf.md: Schuler and Zeller, STVR 2013, section 3.5; mature Java suites


## History
- 2026-11-16 b29: created from Schuler and Zeller, STVR 2013
- 2026-11-16 b54: gained a Sources line from the pseudo-tested methods study
- 2026-11-16 f-b54: pseudo-tested-methods Sources line removed (verifier b54, log 8158): one jsoup method cannot support Schuler and Zeller's counts; stored as crash-kills-hid-stripped-body
