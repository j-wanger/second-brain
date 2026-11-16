---
name: Drop reference-failing and flaky tests before computing mutation score
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Before computing mutation score, exclude generated tests that fail on the reference, run the suite 3 times on the reference, and drop tests whose outcome changes.

## Sources
- notes/items/gh-eth-sri-testsuitebench.md: paper section 3 scoring

## History
- 2026-11-16 b27: created from TestSuiteBench
