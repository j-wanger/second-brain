---
name: Fail CI when tests leave files in the working tree
kind: technique
attached_to:
  - {to: tests-own-their-data, as: technique}
---
After the test suite runs, check the working tree and fail CI if the tests left any files in it.

## Sources
- notes/items/gh-max-sixty-worktrunk.md: tests/AGENTS.md and the CI workflow

## History
- 2026-11-16 b37: created from worktrunk
