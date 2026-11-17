---
name: Validate a trajectory's step numbering and call links
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Check each recorded trajectory with two code validators: step ids run 1 to n with no gaps, and every observation links to a tool call in the same step. Truncated or spliced logs fail.

## Sources
- notes/items/arxiv-org-abs-2510-24702.md: ATIF schema validators in the ADP repo; the note would add them only after a truncated log has happened

## History
- 2026-11-17 b76: created from the Agent Data Protocol paper
