---
name: Test that every path in a configured list exists
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Path or glob lists in check configuration that nobody checks for existence silently match nothing and stay green; a test that every listed path exists catches this.

## Sources
- notes/items/gh-python-cpython-blob-main-tools-build-compute-changes-py.md: a fuzz list glob that never expanded; CPython had such a test and later weakened it

## History
- 2026-11-16 b38: created from CPython's CI change router
- 2026-11-19 b169: moved from check-the-scoring-instrument to guard-fails-closed (consolidation): a glob that matches nothing is empty input that stays green; a test that every listed path exists makes that case fail
