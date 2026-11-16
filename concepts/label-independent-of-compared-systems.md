---
name: Draw ground-truth labels independent of the systems compared
aliases: [pooling bias, judgment holes, Hole@k]
kind: principle
parent: null
hubs:
  - {hub: ground-truth-unknown, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: planted-ground-truth, type: supports, why: "planted items are one way to fix labels before any system runs"}
  - {to: check-the-scoring-instrument, type: supports, why: "a label set built from one system is an instrument that favours it"}
---
Labels drawn from one compared system's output favour that system: what only the others find goes unlabelled and scores as wrong. Label the items a task actually needed, independent of any system being compared.

## Implementations
- notes/items/arxiv-org-abs-2104-08663.md: BEIR measures the unlabelled share of each retriever's top 10 (Hole@10) and relabels one dataset to show the bias

## History
- 2026-11-16 b10: created from BEIR; no idea covered labels pooled from a compared system
