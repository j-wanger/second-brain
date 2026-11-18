---
name: "A gaming matrix left one cell where tabling public pairs passed"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Across a matrix of six attack shapes on 30 tasks, one of 180 cells scored full credit: an answer tabling the public input/output pairs and falling back to the shipped bug passed every held-out probe derived from those inputs.

## Sources
- sources/repos/pooriaarab__benchmark-test-weakening.md: docs/grading.md; one task where bug and fix differ only at a public input; tracked as an open issue

## History
- 2026-11-18 b149: created from the benchmark-test-weakening repo study
