---
name: Prune a topology search by each block's measured influence
kind: technique
attached_to:
  - {to: search-memory-as-tested-factors, as: technique}
---
Optimize each building block alone, score its influence as its optimized score over the optimized base agent's, turn influences into keep probabilities by a softmax (temperature 0.05), and sample topologies only from kept blocks under an agent budget.

## Sources
- notes/items/arxiv-org-abs-2502-02533.md: MASS stage 2; the authors report that removing pruning or the prompt warm-up hurt topology search

## History
- 2026-11-16 b29: created from MASS
