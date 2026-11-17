---
status: dropped
name: A drift probe trained on a model companion's labels did not hold up
kind: finding
attached_to:
  - {to: label-independent-of-compared-systems, as: evidence+}
---
A hidden-state linear probe, labelled by the model companion it was compared with, reached AUROC 0.840 on 35 in-domain examples; a later run had 3 degraded examples and AUROC NaN,; on 1-1.5B models its interventions changed nothing.

## Sources
- notes/items/arxiv-org-abs-2604-13759.md: Cognitive Companion Tables 7 and 8; needs open-weight hidden states

## History
- 2026-11-17 b74: created from the Cognitive Companion paper
- 2026-11-17 f-b74: dropped (verifier b74, log 11431): no comparison against independent labels was made, so nothing shows label bias; now a case-to-avoid Implementations line on label-independent-of-compared-systems
