---
name: Runs where no test executed were scored as resolved
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A widely used grading harness scored runs whose log said "Executed 0 of 0" as resolved, until its parsers were changed to demand non-zero test counts.

## Sources
- notes/items/gh-swe-bench-swe-bench.md: SWE-bench harness grading.py; how many past results were affected is not stated

## History
- 2026-11-16 b23: created from the SWE-bench harness
