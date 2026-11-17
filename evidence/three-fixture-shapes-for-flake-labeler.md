---
name: Replay three fixture shapes against a flake labeler
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Test a flake labeler on three fixture shapes: every attempt fails, a pass then failures, and the same test name under a different class or file, which must not merge.

## Sources
- notes/items/gh-mikepenz-action-junit-report.md: action-junit-report's flaky_retries fixtures and parser tests

## History
- 2026-11-16 b46: created from action-junit-report
