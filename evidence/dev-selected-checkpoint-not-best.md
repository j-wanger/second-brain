---
name: A checkpoint chosen on development data was not the best on test
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
A checkpoint chosen on development data tested 38.89% while an earlier accepted one tested 39.35% (± 2.12 over test repeats); another chose 44.33% against a retrospective 47.00% (± 0.87).

## Sources
- sources/repos/HuangShengZeBlueSky__dsh-harness-evolution.md: docs/METHODS.md and LEADERBOARD.md; the authors read selection mismatch and say it does not justify selecting on test; the first gap is inside the repeat spread

## History
- 2026-11-17 b95: created from the dsh-harness-evolution repo study
