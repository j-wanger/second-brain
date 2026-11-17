---
name: Uniting two reviewer models' findings lowered F1
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence-}
---
Across five reviewer models on 150 diffs, taking the union of two reviewers' findings lowered F1 in every pair: the second model added false findings faster than catches.

## Sources
- notes/items/arxiv-org-abs-2606-15689.md: one run, no significance tests; all models shared one prompt and saw only the diff; the second clause is the note's reading

## History
- 2026-11-17 b82: created from the LLM code review bake-off (arXiv 2606.15689)
