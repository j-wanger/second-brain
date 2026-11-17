---
name: Collapse older tool observations to one-line stubs
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Replace every tool observation older than the last five with a one-line stub saying how many lines were omitted, always keeping the first observation, the task.

## Sources
- notes/items/arxiv-org-abs-2405-15793.md: history_processors.py DefaultHistoryProcessor

## History
- 2026-11-16 b49: created from SWE-agent
