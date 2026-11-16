---
name: "Timestamp gaps overstated tool run time"
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Tool latency taken as the gap between a call's timestamp and its result's timestamp included approval waits, backgrounded commands and session resumes; human-wait tools alone logged about 664 h and 239 h.

## Sources
- notes/items/arxiv-org-abs-2606-30560.md: the dataset's own audit; the paper never splits shell time by executable

## History
- 2026-11-16 b42: created from TraceLab
