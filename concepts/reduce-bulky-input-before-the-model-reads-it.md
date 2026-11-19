---
name: Reduce bulky input to what the task needs before the model reads it
aliases: [tool output reduction, log and page shrinking]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: context-budget, role: primary}
relations: []
---
Reduce bulky tool output or raw input, such as a log, data array, web page or image, to the parts the task needs before the model reads it, keeping errors and edges; a lossy reducer can cause confident errors.

## Implementations
- notes/items/gh-headroomlabs-ai-headroom.md: a compression layer cuts huge build logs and JSON search results before the model sees them, keeping the one fatal line (read, not run)
- sources/repos/headroomlabs-ai__headroom.md: a library and proxy compresses tool outputs, logs, JSON and files with type-specific compressors and keeps originals retrievable by hash

## History
- 2026-11-19 b169: created by the catch-all consolidation of keep-loaded-context-small (review/consolidate/keep-loaded-context-small.json): per-call reduction of bulky input is not what is loaded every turn (verifier b162), and no idea held it; admission rechecked
