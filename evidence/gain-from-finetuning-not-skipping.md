---
name: Most of the gain came from fine-tuning, not from skipping retrieval
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
In a selective-retrieval model, most of the accuracy gain over the base model came from fine-tuning on context, not from skipping retrieval, which matched always retrieving.

## Sources
- notes/items/arxiv-org-abs-2403-10059.md: Table 5 ablation

## History
- 2026-11-16 b58: created from Repoformer (selective retrieval for code completion)
