---
name: Count only executed code that a check depends on
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Checked coverage counts the statements on a dynamic backward slice from an explicit check, divided by all sliceable statements; its gap from statement coverage shows code that runs but no test checks.

## Sources
- notes/items/st-cs-uni-saarland-de-publications-files-schuler-stvr-2013-pdf.md: Schuler and Zeller, STVR 2013, sections 2.2 and 2.5; it took 10 minutes to 2 hours per project, about a reduced mutation run; slicing from a logging call injected into expected-exception tests added 2.5 points

## History
- 2026-11-16 b29: created from Schuler and Zeller, STVR 2013
