---
name: A harness that added a guard per failure grew to 73 hooks
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence-}
---
One agent harness reached about 3,000 issues and PRs in 200 days, a 56-minute suite, 73 hooks and a load scheduler with a 90-minute calibration; issue numbers in its comments suggest each failure added a guard and tests.

## Sources
- notes/items/gh-nirecom-agents.md: the cause is the note author's inference from issue numbers; one repo

## History
- 2026-11-16 b37: created from nirecom agents
