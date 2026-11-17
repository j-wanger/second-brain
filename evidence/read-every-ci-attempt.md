---
name: Read every attempt of a CI run, not the summary
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Read each attempt's named jobs when counting CI results; the run list shows only the latest attempt, so counts from summaries hide earlier failures.

## Sources
- notes/items/arxiv-org-abs-2610-28683.md: the note's takeaway from the false-green case

## History
- 2026-11-16 b43: created from the merge-gate evidence case study (Who Approved This?)
