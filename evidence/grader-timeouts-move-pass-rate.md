---
name: Grader time limits shifted a code benchmark's pass rates
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In a code benchmark's grader, execution time limits alone moved pass@1 and pass@5 by under 0.5 points; the maintainers read larger swings as too many parallel evaluation processes or too short a timeout.

## Sources
- sources/repos/LiveCodeBench__LiveCodeBench.md: LiveCodeBench README; no trial count, model or hardware given

## History
- 2026-11-17 b98: created from the LiveCodeBench repo study
