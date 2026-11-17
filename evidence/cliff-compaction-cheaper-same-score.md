---
name: Rare compaction kept scores and cut cost
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
On SWE-bench Verified at 16K, four compaction methods scored within 2.6 points of each other, and the rare rule-based compaction was about 21-23% cheaper than full context.

## Sources
- notes/items/arxiv-org-abs-2609-26779.md: section 6

## History
- 2026-11-17 b81: created from CliffCompaction
- 2026-11-17 f-b81: moved from stable-prefix-for-cache to keep-loaded-context-small (verifier b81, log 12327): full context is the most cache-stable arm, so the saving comes from carrying fewer tokens
