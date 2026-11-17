---
name: Caching savings grew with prompt size, not with tool-call count
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
---
Caching savings grew with system prompt size, reaching 88-89% at 50k tokens for GPT-5.2 and Sonnet, while the number of tool calls per session (3 to 50) barely changed the saving.

## Sources
- notes/items/arxiv-org-abs-2601-06007.md: Sec. 6 ablations; below about 1,024 tokens nothing caches

## History
- 2026-11-16 b67: created from Don't Break the Cache
