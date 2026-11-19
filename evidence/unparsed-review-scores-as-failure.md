---
name: Score output still unparseable after one re-ask as a failure
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Give output that fails to parse one re-ask with a format-only suffix; if it fails again, score it as finding nothing, with a false-positive rate of 1.0 if it emitted any comments, rather than dropping it.

## Sources
- sources/repos/FoundryHQ-AI__swe-prbench.md: runner.py and scorer.py; a judge-parse fallback halves the overall score

## History
- 2026-11-17 b94: created from the SWE-PRBench repo note
- 2026-11-19 b169: moved from check-the-scoring-instrument to preregister-runs-keep-failures (consolidation): parse failures are scored, not dropped
