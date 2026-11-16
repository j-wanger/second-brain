---
name: Keep reference answers in a file apart from case inputs
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Store reference answers in a separate file from the case inputs, joined by a case id, so a system under test is given inputs that never carry the answer key.

## Sources
- notes/items/arxiv-org-abs-2610-33389.md: data/references.jsonl joined by eval_id; the authors call it an established technique

## History
- 2026-11-16 b34: created from OneCodeReviewBench
