---
name: Take a change's known-flaky list from its base commit
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Read the known-flaky list a change is judged by from its base commit, so the change cannot excuse its own failures as flaky.

## Sources
- notes/items/gh-pramodbasavarajmenasi-siftwise.md: known_flaky in the triage code; unmeasured
- notes/items/slack-engineering-handling-flaky-tests-at-scale-auto-detection-suppression.md: Slack suppressed flaky tests only on main, since a failure on a change may be the change's fault

## History
- 2026-11-16 b38: created from siftwise
- 2026-11-16 b40: Sources line from Slack's flaky-test post
