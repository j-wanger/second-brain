---
name: Agent refactorings left design smell counts unchanged
kind: finding
attached_to:
  - {to: judge-a-change-by-its-measured-effect, as: evidence+}
---
Across agent refactoring commits, design smell counts changed by a median 0.00 (effect size about -0.03); medium-level changes cut the refactored class's lines by a median -15.25, counted only on classes present before and after.

## Sources
- notes/items/arxiv-org-abs-2511-04824.md: section 5.4, DesigniteJava on parent and child; new and deleted classes skipped, so net change is invisible

## History
- 2026-11-17 b82: created from the agentic refactoring study (arXiv 2511.04824 v2)
- 2026-11-17 f-b82: moved from passing-code-still-erodes to judge-a-change-by-its-measured-effect (verifier b82, log 12454): an unchanged smell count shows no erosion, only that refactors made for maintainability did not move the measure
