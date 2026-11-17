---
name: Get test outputs by running the reference, inputs from a model
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Have a model propose test inputs and take each expected output from running the reference implementation, generating until branch coverage reaches 0.9, so the oracles are correct by construction.

## Sources
- notes/items/arxiv-org-abs-2610-15708.md: appendix J

## History
- 2026-11-16 b56: created from SpecForge
