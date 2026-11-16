---
name: The optimized prompt's stated rules recover most of its gain
aliases: [hand-written recipe baseline]
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
  - {to: search-from-an-archive, as: evidence-}
---
Stripping an optimized prompt to its five describable rules recovered about 57% of the gain on 100 tasks; the rest of the search's gain was not significant.

## Sources
- notes/items/arxiv-org-abs-2610-12601.md: hand-written recipe ablation, memorized blocks removed

## History
- 2026-11-16 b8: created from the topic-disjoint prompt-optimization paper
