---
name: Label retried flakes known or new instead of failing the build
aliases: [known-flake list, flaky-new label]
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Retry failing test files; a file that fails then passes is reported as a known flake if listed, or a new flake with higher priority if not. Failing the build on unlisted flakes was tried and reverted within four days.

## Sources
- notes/items/gh-oven-sh-bun-blob-main-test-flaky-tests-txt.md: Bun's CI runner and the history of its strict mode, reverted because unlisted flakes failed builds on main and pull requests; one project

## History
- 2026-11-16 b8: created from Bun's flaky-tests list
