---
name: Every studied project had methods its tests ran but never checked
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Across 21 Java projects and 28K+ methods, every project had pseudo-tested methods, covered yet undetected when the whole body was removed, at 1% to 46% of methods analyzed.

## Sources
- notes/items/arxiv-org-abs-1807-05030.md: Section 4, Descartes extreme transformations

## History
- 2026-11-16 b54: created from the pseudo-tested methods study
