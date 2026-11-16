---
name: Removing asserts lowered mutation score while coverage stayed flat
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Removing 75% of asserts at random cut checked coverage by 36% and mutation score by 29% on average, while statement coverage barely moved. It measures response to deleted asserts only, with no ground-truth oracle quality.

## Sources
- notes/items/st-cs-uni-saarland-de-publications-files-schuler-stvr-2013-pdf.md: Schuler and Zeller, STVR 2013, section 3.4, 100 versions per fraction

## History
- 2026-11-16 b29: created from Schuler and Zeller, STVR 2013
