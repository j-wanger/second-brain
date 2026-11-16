---
name: Retry only the failed tests, with budgets per kind and a stop cap
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Build a retry command for only the failed tests from a per-framework template, give unknown, known-flaky and quarantined tests separate budgets, and stop when failures pass a count or percentage cap, or once red is certain.

## Sources
- notes/items/gh-rwx-research-captain.md: internal/cli/run.go attemptRetries and internal/targetedretries

## History
- 2026-11-16 b38: created from Captain
