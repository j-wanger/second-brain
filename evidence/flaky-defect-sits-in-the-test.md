---
name: "A flaky test's defect usually sits in the test, not the code under test"
kind: finding
attached_to:
  - {to: fix-the-flaky-head, as: evidence+}
---
A flaky test's defect usually sits in the test itself, not in the code under test: commits that fix flakiness mostly change only test code.

## Sources
- notes/items/arxiv-org-abs-2207-01047.md: in JavaScript projects, flaky-test fix commits changed test code and rarely the code under test (counts in flaky-fixes-mostly-test-only)

## History
- 2026-11-18 c: demoted from idea flaky-defect-sits-in-the-test: A measured result ('commits that fix flakiness mostly change only test code'), not a rule; it tells the fixer of fix-the-flaky-head's 'top ones' where to look.
