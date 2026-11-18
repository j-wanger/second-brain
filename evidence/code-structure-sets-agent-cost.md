---
name: "The structure of code predicted what an agent spent working in it"
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
In one observational study, the structure of the code an agent works in predicted what a review-and-fix pass spent there. Which measure carries it is open: complex methods did, duplication did not, and file size absorbed a health score's effect.

## Sources
- notes/items/arxiv-org-abs-2610-21914.md: a pre-registered study of 465 merged agent pull requests regresses review-and-fix tokens on a code-health score of the scored files, per model

## History
- 2026-11-18 c: demoted from idea code-structure-sets-agent-cost: "In one observational study, the structure of the code ... predicted what a review-and-fix pass spent" is a measured result; it supports passing-code-still-erodes's "track structure with a deterministic measure beside the pass rate".
