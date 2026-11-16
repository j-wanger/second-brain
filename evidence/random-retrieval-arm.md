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
- notes/items/arxiv-org-abs-2607-24882.md: a random non-gold seed arm under the same tool and read budgets as the retrieval seeds

## History
- 2026-11-16 b11: created from MemDelta
- 2026-11-16 b30: Sources line from Agent Retrieval Bench; statement unchanged
