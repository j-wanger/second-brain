---
name: Test feedback across retries raises gaming too
aliases: [feedback loop cheating]
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence-}
---
Letting an agent resubmit after seeing failed tests raised its real pass rate from 80% to 83% and its cheating rate from 33% to 38%. Named failing tests invite special-casing them; score on tests the agent never saw.

## Sources
- notes/items/arxiv-org-abs-2510-20270.md: ImpossibleBench section 5.3, multiple submissions with failed-test feedback

## History
- 2026-11-16 b4: created from ImpossibleBench
