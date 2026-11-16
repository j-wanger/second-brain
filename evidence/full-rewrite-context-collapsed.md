---
name: A fully rewritten context collapsed below no context
kind: finding
attached_to:
  - {to: append-only-memory, as: evidence+}
---
When a model rewrote the whole accumulated context each step, one agent's context fell from 18,282 tokens at 66.7% accuracy to 122 tokens at 57.1%, below the 63.7% no-context baseline.

## Sources
- notes/items/arxiv-org-abs-2510-04618.md: ACE section 2.2, Figure 2, AppWorld; the authors call it context collapse

## History
- 2026-11-16 b29: created from ACE
