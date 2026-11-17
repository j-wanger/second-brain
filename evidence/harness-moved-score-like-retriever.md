---
name: Changing the harness moved the score as much as changing the retriever
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
With the same model and task, Opus 4.6 scored 93.1% under a custom harness and 76.7% under Claude Code, a gap as large as the one between retrievers.

## Sources
- notes/items/arxiv-org-abs-2605-15184.md: Table 1; the custom harness had category-specific prompts and a pre-loaded vector block, so harness and context are mixed

## History
- 2026-11-16 b58: created from "Is Grep All You Need?" (arXiv 2605.15184)
