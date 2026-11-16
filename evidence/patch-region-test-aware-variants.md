---
name: Generate wrong variants inside the fix region, aimed at test gaps
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Confine mutations to the functions the reference fix touches, and ask a model that sees the issue, the reference fix and the existing tests for interface-compatible variants that behave differently; a variant passing every test marks a gap.

## Sources
- notes/items/arxiv-org-abs-2604-01518.md: PROBE 3.1-3.2, 10 model requests per instance beside 32 mutation operators

## History
- 2026-11-16 b26: created from PROBE
