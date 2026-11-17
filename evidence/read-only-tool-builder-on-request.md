---
name: A read-only builder agent makes tools on workers' requests
kind: technique
attached_to:
  - {to: grow-the-harness-from-agent-asks, as: technique}
---
A privileged agent that may read the target but never write it builds tools when workers ask, in plain words or as the bash command they want, and returns a footprint-bound, undoable tool, deduplicated against the existing table.

## Sources
- notes/items/arxiv-org-abs-2606-15376.md: CoAgent ToolSmith, Sec. 6.4

## History
- 2026-11-17 b75: created from CoAgent
