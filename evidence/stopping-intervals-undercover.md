---
name: Intervals behind a stopping rule undercovered
kind: finding
attached_to:
  - {to: stop-repeats-on-the-decision, as: evidence-}
---
The stopping rule's Bayesian intervals reached about 80% coverage at 94% nominal in the author's own simulation, and undercover near 0% or 100%, so a stop called precise can be less precise than stated.

## Sources
- notes/items/arxiv-org-abs-2608-14425.md: Section 4, stated limits; requires exchangeable observations and shuffled item order
- notes/items/icml-cc-virtual-2026-74528.md: workshop poster of the same paper; simulation only, one configuration

## History
- 2026-11-17 b77: created from the Bayesian optimal-stopping paper
- 2026-11-17 b77: Sources line from the ICML workshop poster note on the same paper
