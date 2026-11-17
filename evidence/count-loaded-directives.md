---
name: Count directive lines in the always-loaded rule files
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
A script counts directive lines in the agent's always-loaded rule files and prints the count at session start, as an instruction-density number used to cut rules or move them into tools.

## Sources
- notes/items/arxiv-org-abs-2507-11538.md: the note's proposal; worth it only if the number drives cuts

## History
- 2026-11-16 b58: created from IFScale (arXiv 2507.11538)
