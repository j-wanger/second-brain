---
name: Strip injected subagent reports from the compacted region
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
When summarizing old context, drop harness-injected subagent reports from the compacted region, since the assistant's next message restates the result and the reports' output paths are temporary.

## Sources
- sources/repos/nguyenvuthientrang__cliffcompaction.md: dialects/base.py

## History
- 2026-11-18 b144: created from the CliffCompaction repo
