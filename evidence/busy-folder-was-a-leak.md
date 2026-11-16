---
name: A test cleanup failure turned out to be a leaked process
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
The one recorded busy-folder cleanup failure in a CI suite was a real leak: child processes outlived the test file, and awaiting them fixed it. Swallowing cleanup errors, safe where a leftover costs only disk, would have hidden it.

## Sources
- notes/items/gh-pytest-dev-pytest-blob-main-src-pytest-pathlib-py.md: one case, a Windows shard in another project's CI, contrasted with pytest's silent cleanup

## History
- 2026-11-16 b38: created from pytest's temp-dir code
