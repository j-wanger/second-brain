---
name: A scoring step silently fell back to a default during API failures
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
During two bulk judge-call failures, a benchmark's duplicate-grouping step recorded "no duplicates" for hundreds of reviews after three failed attempts, with nothing in its exit status; repaired groups changed no scores either time.

## Sources
- sources/repos/ironbee-ai__code-review-benchmarks.md: docs/LESSONS.md; two incidents; the fallback can only lower precision; the detection check is described, not located in the code read

## History
- 2026-11-17 b133: created from the code-review-benchmarks repo study
