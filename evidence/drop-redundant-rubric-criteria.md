---
name: Drop redundant rubric criteria and reweight correlated ones
kind: technique
attached_to:
  - {to: penalise-each-defect-once, as: technique}
---
When generating a rubric, filter out redundant criteria and reweight correlated ones, so correlated or semantically equivalent sub-rubrics do not accumulate as independent evidence for one underlying signal.

## Sources
- sources/web/arxiv-2602-05125.md: RRD rubric generation for LLM judges and reward modelling; the paper argues overlapping criteria distort aggregation and degrade judge accuracy and RFT rewards (the note gives no numbers)

## History
- 2026-11-24 b188: created from the RRD rubric-generation paper, second source for penalise-each-defect-once
