---
name: Flag suspect items by guessing rate and feasibility ceiling
kind: technique
attached_to:
  - {to: benchmark-contamination, as: technique}
---
After fitting per-item parameters, read a high guessing rate as a flag for contamination or format cues, and low feasibility (a ceiling even strong models miss) as a flag for an underspecified or flawed question.

## Sources
- notes/items/arxiv-org-abs-2505-15055.md: PSN-IRT findings on item quality

## History
- 2026-11-16 b26: created from PSN-IRT
- 2026-11-19 b169: moved from check-the-scoring-instrument to benchmark-contamination (consolidation): item-quality flags are not checks of grading, logging or costing code
