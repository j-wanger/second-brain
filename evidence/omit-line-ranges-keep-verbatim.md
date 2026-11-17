---
name: Omit line ranges with summaries, keep the rest verbatim
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Compress a tool output by omitting line ranges, each shown as one summary line, while kept lines stay verbatim; a header says the output was compressed, and outputs of 512 tokens or fewer are left alone.

## Sources
- notes/items/arxiv-org-abs-2607-02911.md: src/eval/compressing_agent.py, src/config/prompts.py

## History
- 2026-11-17 b81: created from CoACT (action-preserving observation compression)
