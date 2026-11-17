---
name: Separate a bad state from flakiness with two fitted parameters per test
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
  - {to: fix-the-flaky-head, as: technique}
---
Fit each test's retry groups by Bayes to two parameters: pb, a bad state where every retry fails, and pf, failing in a good state, the flakiness score. Trust a narrow posterior; a wide or two-peaked one means collect more.

## Sources
- notes/items/engineering-fb-com-2020-12-10-developer-tools-probabilistic-flakiness.md: Meta's probabilistic flakiness score, in production since mid-2018; a test broken by a config change showed pb near 0.15 and PFS near zero, so it was not blamed as flaky; no thresholds given

## History
- 2026-11-17 b71: created from Meta's flakiness post
