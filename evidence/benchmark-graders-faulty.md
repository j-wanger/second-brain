---
name: Benchmark tests failed correct answers
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
34 SWE-bench Lite problems (11.3%) had flaky tests, 30 of them sometimes failing even the gold patch; in CodeContests, 35 of 122 problems had reference-correct solutions that failed the tests.

## Sources
- notes/items/arxiv-org-abs-2407-21787.md: Brown et al.; the authors re-ran flaky suites 11 times and took a majority

## History
- 2026-11-16 b16: created from Large Language Monkeys
