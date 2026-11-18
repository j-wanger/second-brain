---
name: Escalate compaction in rungs while still over budget
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
When a compacted request is still over budget or the provider reports a context-length error, escalate: keep only 1 recent turn, then cap assistant text at 300 characters and drop thinking, then truncate the summary keeping its newest parts.

## Sources
- sources/repos/nguyenvuthientrang__cliffcompaction.md: engine.py; the last rung is reactive only and never touches the head or kept tail

## History
- 2026-11-18 b144: created from the CliffCompaction repo
