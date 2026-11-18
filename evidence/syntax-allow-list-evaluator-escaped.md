---
name: "An in-process evaluator behind a syntax allow-list was escaped"
kind: finding
attached_to:
  - {to: test-defenses-against-adaptive-attackers, as: evidence+}
---
An evaluator running model-written answers in-process behind a syntax allow-list was escaped by a member name computed at run time that resolved to the constructor, running arbitrary code; a backtracking regex also outlived a terminated worker thread.

## Sources
- sources/repos/pooriaarab__benchmark-test-weakening.md: CHANGELOG for 0.1.0; observed defects with example payloads, no rates

## History
- 2026-11-18 b149: created from the benchmark-test-weakening repo study
