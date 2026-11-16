---
name: Re-enabling suppressed tests was the weak spot
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
After automated suppression of flaky tests, 26% of surveyed developers found re-enabling a suppressed test hard; reruns of quarantined tests and automatic re-enabling were only planned.

## Sources
- notes/items/slack-engineering-handling-flaky-tests-at-scale-auto-detection-suppression.md: a developer survey; the promised follow-up was not found

## History
- 2026-11-16 b40: created from Slack's flaky-test post
