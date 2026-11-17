---
name: Scan builder feedback for holdout inputs
status: dropped
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Check deterministically that no feedback text sent to the builder contains a holdout input string, so hidden grading tests cannot leak into the loop.

## Sources
- notes/items/arxiv-org-abs-2402-13521.md: proposed by the note; untested

## History
- 2026-11-16 b49: created from TGen
- 2026-11-16 f-b49: dropped (verifier b49, log 7321): the note's plan for a project, already a project applies line
