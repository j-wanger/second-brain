---
name: Reject a test that fails on a behaviour-preserving rewrite of the reference
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Keep a generated test only if it passes on the reference, fails on a surviving wrong variant, and passes on mechanical behaviour-preserving rewrites of the reference: renames, operand swaps, if splits, loop forms. This rejected 23% of candidates.

## Sources
- notes/items/arxiv-org-abs-2604-01518.md: PROBE 3.4, libcst transformers; the reference is still the sole oracle, so a test may reject a valid alternative fix

## History
- 2026-11-16 b26: created from PROBE
