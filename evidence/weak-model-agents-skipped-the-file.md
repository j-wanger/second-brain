---
name: Weak-model agents answered without opening the history file
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
---
With GPT-4o-mini, Mem0 led at 78% while coding agents searching the raw history file collapsed (Codex 28%, Claude Code 29%), mostly because they answered without opening the file.

## Sources
- notes/items/arxiv-org-abs-2610-29823.md: MemoryTax §3; one conversation, one run per cell

## History
- 2026-11-16 b59: created from MemoryTax
