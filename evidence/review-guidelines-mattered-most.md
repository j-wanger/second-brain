---
name: Written guidelines mattered more than persona or extra text in a review prompt
kind: finding
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: evidence+}
---
In review-prompt ablations, removing written review guidelines cost 5 points of location match, while persona, chain-of-thought, PR text and Jira text each moved results only 1 to 3 points.

## Sources
- notes/items/arxiv-org-abs-2601-01129.md: RovoDev Sections 5.2-5.3; a weak ablation on an internal 2,068-change set scored with an LLM similarity judge

## History
- 2026-11-16 b32: created from RovoDev Code Reviewer
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): ablation of review-prompt parts shows part value differs
