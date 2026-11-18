---
name: Gate a written task spec with a leak lint and sealed unanimous reviewers
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Gate each model-written task spec with a hard leak lint (no test names, assertions or grader vocabulary), then require unanimous acceptance from sealed reviewers of distinct model families; dissent triggers a rewrite and fresh review, up to a cap.

## Sources
- sources/repos/amazon-agi__BOBA-bench.md: realdiff DESIGN.md; no reviewer sees another's verdict or judges one spec hash twice; the result is recorded in provenance.json

## History
- 2026-11-17 b113: created from the BOBA-bench repository
