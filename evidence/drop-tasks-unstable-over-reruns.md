---
name: Drop any task whose validation outcome changes on rerun
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Run each task's suite with the test patch alone, then with the fix, and require a fail-to-pass test. Repeat each run three times and drop any task whose outcome changes.

## Sources
- notes/items/arxiv-org-abs-2602-23866.md: SWE-rebench V2 validation, sec 3.3; this removed 970 tasks

## History
- 2026-11-16 b17: created from SWE-rebench V2
