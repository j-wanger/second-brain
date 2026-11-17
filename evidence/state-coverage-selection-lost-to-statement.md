---
name: Selecting tests by oracle-state coverage lost to plain statement coverage
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Selecting tests by state field coverage beat random in many projects but lost overall to selection by plain statement coverage; on real faults it beat random ordering in 17 of 27 versions.

## Sources
- notes/items/arxiv-org-abs-2510-03071.md: section IV

## History
- 2026-11-17 b79: created from the State Field Coverage paper
