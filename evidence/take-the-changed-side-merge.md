---
name: Merge by taking whichever side changed each component
kind: technique
attached_to:
  - {to: merge-variants-by-behaviour, as: technique}
---
To merge two descendants, per component take the change from whichever one changed it; if both changed it, take the higher-scoring parent's text. No model synthesis or concatenation is needed.

## Sources
- notes/items/arxiv-org-abs-2610-34027.md: GEPA Algorithm 4, the "original" operator

## History
- 2026-11-16 b63: created from the GEPA merge diagnostic
