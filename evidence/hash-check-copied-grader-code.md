---
name: Hash every copy of shared grader code and fail CI on a difference
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
When shared grader code is copied into every task, hash each copy and fail CI if any differs from the others.

## Sources
- notes/items/gh-facebookresearch-swe-sweep.md: tasks/check_shared.py hashes tests/shared/ in every task

## History
- 2026-11-16 b21: created from SWE-sweep
