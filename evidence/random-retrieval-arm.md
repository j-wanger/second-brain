---
name: Random-retrieval control arm
aliases: [random chunks control]
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Beside the real retriever, run an arm that fills the same budget with random chunks, so relevance is the only change. It separates "relevant content helped" from "extra context helped".

## Sources
- notes/items/arxiv-org-abs-2606-29914.md: MemDelta's S_rand arm against S4 changes only relevance

## History
- 2026-11-16 b11: created from MemDelta
