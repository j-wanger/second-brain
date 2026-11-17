---
name: Make the test runner fail when it collects zero tests
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Have the test runner fail on "collected 0 items", so an empty or broken selection is never read as a pass.

## Sources
- notes/items/arxiv-org-abs-2510-18270.md: TestPrune's runner

## History
- 2026-11-16 b50: created from TestPrune
