---
name: Label a pass and a fail on the same code as flaky
aliases: [same-code rerun, flakiness level tracking]
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Rerun only the failing tests on the same code; a pass and a fail there is a flaky result, not a pass. Track each test's flakiness level and look for the change that moved it.

## Sources
- notes/items/testing-googleblog-com-2016-05-flaky-tests-at-google-and-how-we-html.md: Google presubmit reruns failing tests; a second tool watches flakiness levels; auto-quarantine of flaky tests "could easily mask a real race condition"

## History
- 2026-11-16 b6: created from Google's flaky tests post
