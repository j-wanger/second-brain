---
name: "Merging several review runs raised F1 and recall"
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
Merging k runs of a cheap reviewer into 0-3 deduplicated issues raised F1 43.7% and recall 119% (k=10); k=5 beat one pass of a stronger model at lower cost. Gains flattened past k=5; the cap was not separated.

## Sources
- notes/items/arxiv-org-abs-2509-01494.md: RQ3, npr_review.py REFINE_PROMPT; cap confound inferred by the note

## History
- 2026-11-16 b55: created, from the SWR-Bench paper note
