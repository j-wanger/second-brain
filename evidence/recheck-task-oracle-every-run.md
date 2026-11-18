---
name: Recheck every benchmark task's oracle before each run
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before every evaluation run, confirm that each task's test fails without the reference fix and passes with it, as a gate in the runner rather than a one-time setup step.

## Sources
- notes/items/arxiv-org-abs-2507-18755.md: 123-task benchmark, Sec. IV-A
- sources/repos/microsoft__SWE-bench-Live.md: evaluation/README.md advises rerunning the gold patch three times on the user's machine at eval time, since Docker does not isolate fully; gold side only, advised not gated, and the denominator becomes the locally valid subset (unmeasured)

## History
- 2026-11-16 b50: created from Meta's agentic program repair paper
- 2026-11-18 b141: Sources line from the SWE-bench-Live repo study
