---
name: "Check required evidence fields before calling a judge"
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Map each criterion to the evidence fields it requires; if they are missing return incomplete, if present but irrelevant return not_applicable, and in neither case call the model.

## Sources
- notes/items/arxiv-org-abs-2607-03100.md: a pre-model gate on each criterion's evidence packet
- sources/repos/gasper60ti__flow-a11y.md: dynamic_wcag_analyzer.py; warning, incomplete and not_applicable gate decisions skip the model

## History
- 2026-11-16 b42: created from Flow-A11y
- 2026-11-17 b126: Sources line added from the flow-a11y repo study
