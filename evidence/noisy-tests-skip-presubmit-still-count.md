---
name: A test of unknown cause stops blocking others but still counts
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Mark a test noisy when it fails more than once within a few hours after submit, cause unknown: ignore it before submit so unrelated authors are not blocked, but keep it running and counting toward the release status.

## Sources
- notes/items/dropbox-tech-tech-2019-05-athena-our-automated-build-health-management-system.md: Athena's noisy state

## History
- 2026-11-16 b44: created from Dropbox's Athena post; an unknown result is kept apart from pass and fail without blocking others
