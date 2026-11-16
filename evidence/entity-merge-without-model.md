---
name: Extract and merge memory entities without a model
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Extract entities from new memories with a rule-based NLP tool, not a model, and merge an entity only on exact normalized text or embedding cosine of 0.95 or above.

## Sources
- notes/items/gh-mem0ai-mem0.md: spaCy extraction and a separate entity collection in the v3 write path; unmeasured

## History
- 2026-11-16 b40: created from the mem0 repo
