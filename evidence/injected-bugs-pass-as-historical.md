---
name: Model judges could not tell injected bugs from historical ones
kind: finding
attached_to:
  - {to: planted-ground-truth, as: evidence+}
---
Two LLM judges told injected bug patches from 700 size-matched historical bug patches at about 52% pairwise accuracy, while positive controls with planted artifacts were caught at 84-92%.

## Sources
- notes/items/arxiv-org-abs-2609-36635.md: Section 4.6; shows only that two models cannot tell the patches apart

## History
- 2026-11-16 b27: created from WitnessGym
