---
name: Hundreds of a benchmark's expected test ids were truncated
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In one benchmark split, 676 expected test ids were truncated mid-parameter, 47 of them ambiguous; the grader matched them by prefix, a data defect patched inside grading code meant to be benchmark-agnostic.

## Sources
- sources/repos/SWE-bench__SWE-bench.md: grading.py comment citing issue 290 on SWE-bench Verified; no counting method given

## History
- 2026-11-17 b104: created from the SWE-bench repo study
