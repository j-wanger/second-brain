---
name: Keep a floor on each item's sampling probability
kind: technique
attached_to:
  - {to: adaptive-eval-gain-is-early, as: technique}
---
When sampling evaluation items non-uniformly, keep a floor on each item's probability; spiky query distributions slow the band, betting-based ones most.

## Sources
- notes/items/arxiv-org-abs-2607-17409.md: section 5.2, theorems 5.1 and 5.2; the allowed bet range shrinks as the smallest query probability falls

## History
- 2026-11-17 b76: created from the anytime-valid LLM evaluation paper
