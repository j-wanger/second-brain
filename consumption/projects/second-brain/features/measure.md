---
type: feature
name: "Batch measurement"
project: second-brain
status: built
implemented_in: ["scripts/measure.py"]
governed_by:
  - {concept: obligations-before-prohibitions, status: met, how: "Headline is work done and judged right; caps come second.", check: "./sb measure"}
  - {concept: no-weighted-composite-score, status: met, how: "No combined score; each outcome counted on its own.", check: "./sb measure"}
  - {concept: small-gaps-need-intervals, status: partial, how: "Counts shown beside rates, but no intervals.", check: "none"}
  - {concept: evaluate-memory-over-time, status: partial, how: "Snapshots per batch, but older decisions are never re-judged as the store grows.", check: "none"}
---
Per-batch numbers: what was planned and done, outcomes, verifier verdicts and reworded sign-offs first; size limits second.

## Gaps
- small-gaps-need-intervals: Counts shown beside rates, but no intervals.
- evaluate-memory-over-time: Snapshots per batch, but older decisions are never re-judged as the store grows.

## History
- 2026-11-16 s2: created from the process audit
