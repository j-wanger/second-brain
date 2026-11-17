---
name: Re-append the original task after each compaction summary
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
After a compaction event, deterministically re-append the first user message after the summary, introduced as the original task being worked on.

## Sources
- notes/items/arxiv-org-abs-2610-31778.md: appendOriginalPrompt in the patched scaffold; no result reported for it in the note

## History
- 2026-11-16 b63: created from the compaction-friendly benchmarks paper
