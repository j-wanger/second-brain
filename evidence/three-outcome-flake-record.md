---
name: Record fail-then-pass, fail-then-fail and censored, and rank by first-attempt failures
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Record three outcomes per failing file and commit: fail-then-pass, fail-then-fail, and censored (a cancelled or superseded rerun, or a missing record); rank files by first-attempt failures, which do not depend on the rerun budget.

## Sources
- notes/items/arxiv-org-abs-2603-23054.md: the note's proposal from the paper's censoring view

## History
- 2026-11-16 b41: created from the SCOUT flaky-triage paper
