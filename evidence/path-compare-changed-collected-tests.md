---
name: Path comparison bugs silently changed which tests ran
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: guard-fails-closed, as: evidence+}
---
In one test runner, a Windows short path spelling collected 0 tests; a link-following identity check then ran linked tests twice; on volumes reporting file ID 0, passing one test file collected all 961 tests.

## Sources
- notes/items/gh-pytest-dev-pytest-issues-11895.md: pytest issues 11895, 12039 and 14864 over 2.5 years

## History
- 2026-11-16 b38: created from pytest issue 11895 and its follow-ups
