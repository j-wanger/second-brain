---
name: "Mark code versions in the recorded history"
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
When replayed code changes, write a marker into the history at the changed branch, so old histories replay the old branch and new runs take the new one.

## Sources
- notes/items/gh-temporalio-sdk-python.md: workflow patched() and internal logic flags

## History
- 2026-11-17 b69: created from the Temporal Python SDK
