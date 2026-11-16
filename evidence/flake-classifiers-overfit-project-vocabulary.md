---
name: Test-code flakiness classifiers failed on new projects
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
Earlier classifiers that guessed flakiness from test code reported F1 above 0.9, but replications showed they overfit project vocabulary and failed on new projects or later revisions.

## Sources
- notes/items/arxiv-org-abs-2602-05465.md: replications cited in the flaky-test classification study's intent

## History
- 2026-11-16 b12: created from the LLM flaky-test classification study
