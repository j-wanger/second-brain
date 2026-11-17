---
name: Agent refactorings left design smell counts unchanged
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
Across agent refactoring commits, design smell counts changed by a median 0.00 (effect size about -0.03); medium-level changes cut the refactored class's lines by a median -15.25, counted only on classes present before and after.

## Sources
- notes/items/arxiv-org-abs-2511-04824.md: section 5.4, DesigniteJava on parent and child; new and deleted classes skipped, so net change is invisible

## History
- 2026-11-17 b82: created from the agentic refactoring study (arXiv 2511.04824 v2)
