---
name: Run the slow check by default; each skip needs a listed reason
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
A CI router turns an expensive check on by default and skips it only for paths on a named list, and every event other than a pull request sets every run flag true.

## Sources
- notes/items/gh-python-cpython-blob-main-tools-build-compute-changes-py.md: Tools/build/compute-changes.py; the non-PR fallback was the one branch with no test

## History
- 2026-11-16 b38: created from CPython's CI change router
