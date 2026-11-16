---
name: Diagnose each failure in fixed fields before rewriting
kind: technique
attached_to:
  - {to: verbal-reflection-on-failure, as: technique}
---
Before the rewrite, the analyzer returns a fixed JSON record per failure: missing facts, distorted facts, lost state variables, issue categories and remediation advice; the rewriter samples these records and grounds each change in them.

## Sources
- notes/items/arxiv-org-abs-2510-00615.md: ACON history regression prompt; 30 sampled analyses per candidate, five candidates per round

## History
- 2026-11-16 b29: created from ACON
