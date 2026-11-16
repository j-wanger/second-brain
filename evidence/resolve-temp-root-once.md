---
name: Resolve the temp root once, before creating anything under it
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
A test runner resolves its temp root to one canonical path once, at the boundary and before creating anything, so every test and path comparison receives the same spelling.

## Sources
- notes/items/gh-pytest-dev-pytest-blob-main-src-pytest-pathlib-py.md: getbasetemp resolves tempfile.gettempdir() with Path.resolve(); unmeasured

## History
- 2026-11-16 b38: created from pytest's temp-dir code
