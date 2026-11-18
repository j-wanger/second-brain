---
name: "Hostile scoring jobs slowed honest ones but left scores correct"
kind: finding
attached_to:
  - {to: bound-guard-cost-on-hostile-input, as: evidence+}
---
With 8 hostile and 8 honest scoring requests in flight on a pool of four killable children, every honest score stayed correct but the slowest took about 8.7 s, against about 240 ms with 1 or 3 hostile requests.

## Sources
- sources/repos/pooriaarab__benchmark-test-weakening.md: docs/grading.md, two runs (8.7 s and 8.68 s); one FIFO queue

## History
- 2026-11-18 b149: created from the benchmark-test-weakening repo study
