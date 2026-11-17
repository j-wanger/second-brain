---
name: Give the reflection arm and the raw arm the same information
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
To measure what model processing adds, give the reflection arm and the raw-record arm identical information, so their difference is only the processing; keep the no-memory arm byte-identical to the first prompt.

## Sources
- notes/items/arxiv-org-abs-2610-41433.md: m1/memory.py arm design

## History
- 2026-11-16 b52: created from the failure-memory study
