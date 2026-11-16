---
name: Report the share of kills made by assertions
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Classify each mutant kill as explicit (an assertion error) or implicit (any other exception), and report the explicit share beside the raw mutation score.

## Sources
- notes/items/st-cs-uni-saarland-de-publications-files-schuler-stvr-2013-pdf.md: Schuler and Zeller, STVR 2013, section 3.5, from the test runner's failure type

## History
- 2026-11-16 b29: created from Schuler and Zeller, STVR 2013
