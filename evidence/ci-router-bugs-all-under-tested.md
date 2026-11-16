---
name: Every bug in a CI path router made CI run less, unflagged
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
Over 17 commits of a CI path router, every recorded bug made CI run less than it should, was found by a person, not a test, and flagged by nothing; an empty diff from a misread base ran no tests.

## Sources
- notes/items/gh-python-cpython-blob-main-tools-build-compute-changes-py.md: CPython, February 2025 to July 2026; four bugs read in the history

## History
- 2026-11-16 b38: created from CPython's CI change router
