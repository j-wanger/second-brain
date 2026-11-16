---
name: Automated in-source suppression of flaky tests raised the main pass rate
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Detecting flaky tests from CI results and disabling each in source through a ticket-linked pull request raised main's pass rate from 19.82% to 96% and cut test job failures from 56.76% to 3.85%; 1,185 automated pull requests.

## Sources
- notes/items/slack-engineering-handling-flaky-tests-at-scale-auto-detection-suppression.md: Slack's version 2, July 2020 to February 2021; 553 hours saved is an estimate; rerun counts and thresholds not given

## History
- 2026-11-16 b40: created from Slack's flaky-test post
