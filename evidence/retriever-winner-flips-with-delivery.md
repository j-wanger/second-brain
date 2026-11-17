---
name: Which retriever won depended on how results were delivered
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
On 116 LongMemEval-S questions, inline grep beat inline vector retrieval on all 10 harness-model pairs; with results delivered as a file the agent had to open, vector beat grep on 5 of 10.

## Sources
- notes/items/arxiv-org-abs-2605-15184.md: Table 1; literal-span chat QA, one run per cell, GPT-4o judge, no intervals; not claimed for code

## History
- 2026-11-16 b58: created from "Is Grep All You Need?" (arXiv 2605.15184)
