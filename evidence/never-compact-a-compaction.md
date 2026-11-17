---
name: Drop the old summary instead of folding it in
kind: technique
attached_to:
  - {to: derive-from-raw-not-prior-summaries, as: technique}
---
At each compaction, detect the previous summary block by its header and drop it rather than folding it in, so each new block covers only turns since the last compaction and summaries cannot drift.

## Sources
- notes/items/arxiv-org-abs-2609-26779.md: section 2.3, cliff.py compact

## History
- 2026-11-17 b81: created from CliffCompaction
