---
name: "Check required evidence fields before calling a judge"
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Map each criterion to the evidence fields it requires; if they are missing return incomplete, if present but irrelevant return not_applicable, and in neither case call the model.

## Sources
- notes/items/arxiv-org-abs-2607-03100.md: a pre-model gate on each criterion's evidence packet

## History
- 2026-11-16 b42: created from Flow-A11y
