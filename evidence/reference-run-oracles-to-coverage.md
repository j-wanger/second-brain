---
name: Get test outputs by running the reference, inputs from a model
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Have a model propose test inputs and take each expected output from running the reference implementation, generating until branch coverage reaches 0.9, so the oracles are correct by construction.

## Sources
- notes/items/arxiv-org-abs-2610-15708.md: appendix J
- sources/repos/ccsnow127__SpecForge.md: repo validator.py runs each generated test on the reference; a failing one has its assertion values patched to the reference output, kept if it then passes

## History
- 2026-11-16 b56: created from SpecForge
- 2026-11-17 b118: Sources line from the SpecForge repo (assertion auto-fix the README omits); statement unchanged
