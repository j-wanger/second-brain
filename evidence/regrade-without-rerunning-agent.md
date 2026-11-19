---
name: Replay only the grader when grading failed
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
When grading failed but the agent's work survived, replay only the grader on that work instead of re-running the agent; rerun the agent only when it never took a turn or stalled.

## Sources
- notes/items/arxiv-org-abs-2609-36730.md: outcomes.py reverify and rerun outcomes
- sources/repos/SprocketLab__librarydesignbench.md: outcomes.py; a stop at a cost or turn limit counts as a fair finished outcome, not a fault

## History
- 2026-11-16 b52: created from LibraryDesignBench
- 2026-11-17 b105: Sources line from the LibraryDesignBench repo study
- 2026-11-19 b169: moved from check-the-scoring-instrument to retry-only-on-the-cause (consolidation): retries only the failed part (grader), by cause
