---
name: "On changing requirements, regressions sink the strict pass rate"
kind: finding
attached_to:
  - {to: score-final-state, as: evidence+}
---
On multi-checkpoint tasks where later checkpoints rerun earlier tests, strict pass (all groups, regression included) was 12.2-16.3% against 65.8-74.0% core pass; regression accounted for 1,178 of 1,435 final failures in the best run.

## Sources
- notes/items/gh-humanlayer-advanced-context-engineering-for-coding-agents-blob-main-benchmark.md: SlopCodeBench scoreboard post, 36 problems, one run per model and setting

## History
- 2026-11-16 b14: created from the SlopCodeBench post
