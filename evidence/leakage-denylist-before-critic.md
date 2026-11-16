---
name: Screen proposed harness edits with a leakage denylist before any model critic
kind: technique
attached_to:
  - {to: holdout-matches-the-claim, as: technique}
  - {to: deterministic-baseline-first, as: technique}
---
Before any model critic, screen each proposed edit with a deterministic denylist (credentials, grader paths such as /tests and reward.txt, every benchmark task name) to block evaluation leakage into the harness.

## Sources
- notes/items/gh-google-research-rrsi.md: rrsi/critic.py; the model critic that follows has no reported rejection rate

## History
- 2026-11-16 b21: created from RRSI
