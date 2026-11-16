---
name: Score a generated bug's realism by its diff's nearness to real bug diffs
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Embed the correct-to-buggy diff and reward the mean cosine similarity to the 5 nearest diffs in a pool of real bugs, minus a running baseline, clipped, as a small extra reward.

## Sources
- notes/items/arxiv-org-abs-2607-03523.md: Anchored Self-Play code_embedding.py and _embed_advantage; needs an embedding API in the loop

## History
- 2026-11-16 b26: created from Anchored Self-Play
