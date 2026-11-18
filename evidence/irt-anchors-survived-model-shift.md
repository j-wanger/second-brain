---
name: Item-response anchors survived model shift where correctness clusters broke
kind: finding
attached_to:
  - {to: subset-stratified-by-past-outcome, as: evidence+}
---
Anchor items chosen on item-response embeddings held up for newer models and 40 specialized domain models, while anchors chosen by clustering raw correctness vectors broke on the specialized models.

## Sources
- notes/items/arxiv-org-abs-2402-14992.md: tinyBenchmarks section 5, by-date and specialized-model splits

## History
- 2026-11-17 b78: created from tinyBenchmarks
