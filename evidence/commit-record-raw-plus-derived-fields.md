---
name: Store each past commit as raw message and diff plus model-written search fields
kind: technique
attached_to:
  - {to: raw-value-summary-key, as: technique}
---
A model rewrites each historical commit into a record keeping the raw message and raw diff beside derived fields (keywords, symptoms, root cause, summarized solution), and the record is embedded for search.

## Sources
- notes/items/arxiv-org-abs-2603-13258.md: MemCoder section 3.1, FAISS index synced before each run

## History
- 2026-11-16 b50: created from MemCoder
