---
name: Raise difficulty with transforms that keep the planted bug
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Apply bug-preserving transforms (helper insertion, call rerouting, state bundling) 1 to 10 times, rebuilding after each and reverting any step after which the known witness no longer fails.

## Sources
- notes/items/arxiv-org-abs-2609-36635.md: Section 3.3, Table 6; on 900 cases, witness success fell as context length and transform depth grew (Table 3)
- sources/repos/HarminChee__WitnessGym.md: one attempt per transformation, kept only if the witness still reproduces; a rejected step is recorded, never claimed

## History
- 2026-11-16 b27: created from WitnessGym
- 2026-11-17 b94: Sources line from the WitnessGym repo note
