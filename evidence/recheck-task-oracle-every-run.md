---
name: Recheck every benchmark task's oracle before each run
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before every evaluation run, confirm that each task's test fails without the reference fix and passes with it, as a gate in the runner rather than a one-time setup step.

## Sources
- notes/items/arxiv-org-abs-2507-18755.md: 123-task benchmark, Sec. IV-A

## History
- 2026-11-16 b50: created from Meta's agentic program repair paper
