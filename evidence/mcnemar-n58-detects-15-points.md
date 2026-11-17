---
name: A paired test on 58 tasks detects only about 15-point gaps
status: dropped
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
With 58 discriminative tasks, a paired McNemar test detects only differences of about 15 points, so smaller instruction effects need repeat runs.

## Sources
- notes/items/arxiv-org-abs-2604-11088.md: the note's power reading of the study design

## History
- 2026-11-16 b58: created from "Guardrails Beat Guidance" (arXiv 2604.11088)
- 2026-11-16 f-b58: dropped (verifier b58, log 8933): a power calculation, not a measured result; held as an unmeasured Implementations line on small-gaps-need-intervals
