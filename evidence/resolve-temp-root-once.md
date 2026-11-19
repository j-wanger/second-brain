---
name: Resolve the temp root once, before creating anything under it
kind: technique
attached_to:
  - {to: fix-the-class-at-a-shared-point, as: technique}
---
A test runner resolves its temp root to one canonical path once, at the boundary and before creating anything, so every test and path comparison receives the same spelling.

## Sources
- notes/items/gh-pytest-dev-pytest-blob-main-src-pytest-pathlib-py.md: getbasetemp resolves tempfile.gettempdir() with Path.resolve(); unmeasured

## History
- 2026-11-16 b38: created from pytest's temp-dir code
- 2026-11-19 b169: moved from check-the-scoring-instrument to fix-the-class-at-a-shared-point (consolidation): canonicalizing the temp root once at the runner boundary every test passes through fixes the path-spelling class at a shared point
