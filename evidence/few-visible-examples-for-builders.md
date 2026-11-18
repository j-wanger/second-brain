---
name: "A builder agent needs a couple of visible examples, not many"
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
In one study (three runs per cell, large spread), a builder agent scored far higher with two visible example cases than none; four were no better and one task fell.

## Sources
- notes/items/arxiv-org-abs-2610-13361.md: AgentSWE varies the visible dev cases a builder sees (0, 2, 4) and grades the delivery on held-out cases; the note reads more as not better past two (inferred from n=3)

## History
- 2026-11-18 c: demoted from idea few-visible-examples-for-builders: 'In one study (three runs per cell)... two visible example cases than none' is a measured result; it supports 'the outside check... also picks what it learns from. Without one it gets worse'.
