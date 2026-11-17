---
name: Rare compaction kept scores and cut cost
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
---
On SWE-bench Verified at 16K, four compaction methods scored within 2.6 points of each other, and the rare rule-based compaction was about 21-23% cheaper than full context.

## Sources
- notes/items/arxiv-org-abs-2609-26779.md: section 6

## History
- 2026-11-17 b81: created from CliffCompaction
