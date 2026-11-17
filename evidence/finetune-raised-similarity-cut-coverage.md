---
name: Fine-tuning raised similarity to references while cutting coverage
kind: finding
attached_to:
  - {to: search-on-denser-proxy, as: evidence-}
---
Fine-tuning (QLoRA) raised cosine similarity of generated instruction files to reference files while cutting category coverage to 16.6%, so the similarity score moved against quality.

## Sources
- notes/items/arxiv-org-abs-2611-02383.md: Section 6

## History
- 2026-11-17 b81: created from the agent instruction-file template study
