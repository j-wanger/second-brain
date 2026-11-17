---
name: "Grade free text by marking reference hits with point IDs, checked in code"
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
One model call returns schema-constrained JSON: the output split into numbered points, each reference item marked hit or not with the point that hit it; code checks IDs and enums and retries up to three times.

## Sources
- notes/items/arxiv-org-abs-2509-01494.md: swrbench/evaluation_struct.py verify_change_pr_answer
- sources/repos/ZZR0__SWRench.md: the repo again; each ground-truth change can be hit by at most one predicted point

## History
- 2026-11-16 b55: created, from the SWR-Bench paper note
- 2026-11-17 b109: Sources line from the SWRBench repo study
