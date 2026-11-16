---
name: An apparent flake was a dead list entry plus unordered iteration
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
A test that failed only sometimes looked flaky but came from a dead list entry combined with set iteration order that changes per process; it was fixed in source.

## Sources
- notes/items/gh-python-cpython-blob-main-tools-build-compute-changes-py.md: CPython PR 145641; one case

## History
- 2026-11-16 b38: created from CPython's CI change router
