---
name: Flake alerts on code a change never touched were mostly false
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Before a touch check, a new-flaky-test gate piloted over 618 PRs had 56% false positives, all infrastructure flakes on unrelated PRs; it now counts a new flake only if the PR touched the test's package.

## Sources
- notes/items/camunda-github-io-camunda-flaky-test-gate.md: filter_by_touch_check

## History
- 2026-11-16 b65: created from Camunda's flaky test gate
