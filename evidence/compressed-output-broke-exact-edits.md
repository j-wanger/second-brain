---
name: Compressed tool output broke exact edits and counts
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
---
Compressing search and file output broke byte-exact SEARCH/REPLACE anchors, so patch applies fell from 27/40 to 15/40, and compressed search output piped into shell counters gave silent wrong answers.

## Sources
- notes/items/arxiv-org-abs-2607-12161.md: Section 11 failure modes

## History
- 2026-11-16 b18: created from Token Reduction Is Not Cost Reduction
