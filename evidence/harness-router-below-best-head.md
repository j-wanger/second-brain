---
name: A learned per-input router among harnesses lost to the best single one
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence-}
---
A model router that chose, per input, among harnesses evolved in separate search branches fell below the best single harness in two of four settings.

## Sources
- notes/items/arxiv-org-abs-2609-37834.md: Section 3 and Appendix D; trained on cases only one head solved; single runs

## History
- 2026-11-16 b56: created from the branched harness search paper
- 2026-11-16 f-b56: attachment kept (verifier b56, log 8569): match-compute-to-difficulty, choose a method per task, is the general case of routing each input among harnesses, so the b56 store_gap is withdrawn
