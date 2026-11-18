---
name: Rank observations into the summarizer's budget and mark the rest
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
When a session exceeds the summarizer's budget (256 observations, 3,000 characters each), keep the highest scorers by kind, first and last position, and recency; replace the rest with one marker pointing to the originals by id.

## Sources
- sources/repos/akitaonrails__ai-memory.md: ai-memory consolidation projection; user prompts rank highest (unmeasured)

## History
- 2026-11-17 b111: created from the ai-memory repo study
