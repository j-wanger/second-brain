---
name: At a handoff, short results verbatim, long logs as a command
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
When one agent passes results to another, keep short results such as exit codes and failing test names verbatim, and replace long logs with the command that re-runs them.

## Sources
- notes/items/arxiv-org-abs-2609-26779.md: proposed by the note from the 500-character rule, not tested

## History
- 2026-11-17 b81: created from CliffCompaction
