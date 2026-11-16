---
name: Filtering flaky results by failure rate hid real breakage
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
Dropping results of tests whose failure rate over 50 main runs passed a threshold raised main stability from 61% to 90% in a week; then broken new tests reached main, a failed fix passed, and a backend outage failed CI.

## Sources
- notes/items/slack-engineering-handling-flaky-tests-at-scale-auto-detection-suppression.md: Slack's version 1; new tests with no history counted as flaky

## History
- 2026-11-16 b40: created from Slack's flaky-test post
