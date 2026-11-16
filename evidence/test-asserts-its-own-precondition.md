---
name: A pinning test fails on CI when its precondition is not met
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
A regression test checks that the condition it pins actually occurs, and fails on CI (skips locally) when it does not, so it cannot quietly stop testing that case.

## Sources
- notes/items/gh-pytest-dev-pytest-issues-11895.md: test_collect_short_file_windows fails on CI if mkdtemp returns no short name; the note adds that a platform-gated path is exercised only by that platform's CI leg

## History
- 2026-11-16 b38: created from pytest issue 11895 and its follow-ups
