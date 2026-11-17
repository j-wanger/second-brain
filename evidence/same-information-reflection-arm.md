---
name: Give the reflection arm and the raw arm the same information
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
To measure what model processing adds, give the reflection arm and the raw-record arm identical information, so their difference is only the processing; keep the no-memory arm byte-identical to the first prompt.

## Sources
- notes/items/arxiv-org-abs-2610-41433.md: m1/memory.py arm design
- sources/repos/Weypher__agent-failure-memory.md: one capped failure record (head and tail, 2000 characters per message, 6000 for the final test log) feeds every arm: verbatim, a schema-bound lesson, or a deterministic digest

## History
- 2026-11-16 b52: created from the failure-memory study
- 2026-11-17 b108: Sources line from the study's repo
