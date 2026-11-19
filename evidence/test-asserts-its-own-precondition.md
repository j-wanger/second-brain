---
name: A pinning test fails on CI when its precondition is not met
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
A regression test checks that the condition it pins actually occurs, and fails on CI (skips locally) when it does not, so it cannot quietly stop testing that case.

## Sources
- notes/items/gh-pytest-dev-pytest-issues-11895.md: test_collect_short_file_windows fails on CI if mkdtemp returns no short name; the note adds that a platform-gated path is exercised only by that platform's CI leg
- notes/items/gh-nodejs-node-pull-64698.md: Node's rmSync retry test first proves the file lock holds with maxRetries 0 before timing the retries

## History
- 2026-11-16 b38: created from pytest issue 11895 and its follow-ups
- 2026-11-17 b78: Sources line added from Node PR 64698
- 2026-11-19 b169: moved from check-the-scoring-instrument to guard-fails-closed (consolidation): a test that fails when the condition it pins is absent blocks instead of passing when it has nothing to check
