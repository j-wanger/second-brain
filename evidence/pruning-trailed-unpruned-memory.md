---
name: Pruned lessons trailed unpruned memory in one ablation
kind: finding
attached_to:
  - {to: note-is-a-bet, as: evidence-}
---
In an ARC ablation (GPT-5.4, step 400), lessons with add plus delete scored 64.0, below append-only lessons written without seeing the prior store (70.0) and raw trajectories (76.6); pruning beat only append-only with the store visible (50.0).

## Sources
- notes/items/arxiv-org-abs-2605-12978.md: memory-collapse study, Section 6.4, Table 5; one model and one benchmark; the authors say raw histories grow without bound

## History
- 2026-11-18 f-assess: created (assessment item 6): the idea's own source shows pruning helped only against append-only with the prior store visible; keeping every lesson or every raw trajectory scored higher
