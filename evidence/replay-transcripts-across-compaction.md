---
name: "Replay real transcripts across compaction to check kept agreements"
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Before building a fix, replay real transcripts across their compaction events, list the standing agreements stated before each, and check whether the summary holds them: substring checks first, a model judge only on misses.

## Sources
- notes/items/arxiv-org-abs-2608-11242.md: proposed by the note as a measurement before any build

## History
- 2026-11-16 b42: created from the side-constraint compaction paper
