---
status: dropped
dropped_why: "verifier b81, log 12357: fine-tuning did not search on cosine similarity, so it is no case of optimising a denser proxy, and coverage is keyword matching on headings, not quality"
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
- 2026-11-17 f-b81: dropped (verifier b81, log 12357: fine-tuning did not search on cosine similarity, so it is no case of optimising a denser proxy, and coverage is keyword matching on headings, not quality)
