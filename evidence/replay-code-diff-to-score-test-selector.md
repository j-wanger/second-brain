---
name: Score a test selector by replaying past changes without their test edits
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Measure a test selector's recall from history: apply only a past change's non-test diff to its base, run the full suite, and check the selector picked every failing test file.

## Sources
- notes/items/arxiv-org-abs-2605-06125.md: adapted from TEBench's V-0.5 version (commit minus test-file changes); proposed, not run

## History
- 2026-11-16 b33: created from TEBench
