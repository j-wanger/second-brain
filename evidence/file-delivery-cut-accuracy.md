---
name: Results delivered as a file instead of inline cut accuracy sharply
kind: finding
attached_to:
  - {to: reading-is-a-stage, as: evidence+}
---
Delivering the same retrieved results as a file the agent must open, instead of inline, cut Codex with GPT-5.4 from 93.1% to 55.2% on 116 chat-memory questions; the sign of the change differed by model.

## Sources
- notes/items/arxiv-org-abs-2605-15184.md: Table 1; one run per cell, n=116

## History
- 2026-11-16 b58: created from "Is Grep All You Need?" (arXiv 2605.15184)
- 2026-11-19 b169: moved from keep-loaded-context-small to reading-is-a-stage (consolidation): same retrieved results read as a file vs inline changed accuracy: how retrieved material is read
