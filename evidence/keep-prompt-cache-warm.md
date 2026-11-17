---
name: Warm the prompt cache before parallel calls and compact only on state change
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Before running many identical prompts in parallel, send one request first to warm the prompt cache; in an agent loop, run context compaction only when the state changes, so the cache stays warm.

## Sources
- notes/items/arxiv-org-abs-2610-14808.md: Sect. 3.2 and 3.3; cache hit rates not reported

## History
- 2026-11-16 b56: created from Testuary
