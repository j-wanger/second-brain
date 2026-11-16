---
name: Pick parents by a mix of uniform and score-softmax sampling
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
Take the top-k rounds by mean score, always add the first round, then sample a parent by a weighted mix: a uniform share plus a softmax over scores, so lower-scoring candidates keep a chance.

## Sources
- notes/items/arxiv-org-abs-2410-10762.md: AFlow data_utils.py; the weights differ between the code (0.2 and 0.3) and the paper's two stated pairs

## History
- 2026-11-16 b29: created from AFlow
