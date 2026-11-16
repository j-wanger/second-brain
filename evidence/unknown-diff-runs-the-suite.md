---
name: Path-filtered CI runs the suite when the diff is unknown
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
When CI skips suites whose inputs did not change, an unknown or failed diff runs the suite rather than skipping it. Hand-kept input lists with no test checking them drift.

## Sources
- notes/items/gh-open-inspect-background-agents.md: .github/workflows/coverage.yml; the drift limit is the note's judgment

## History
- 2026-11-16 b37: created from Open-Inspect background agents
