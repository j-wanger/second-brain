---
name: "More code context left test smells unchanged"
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
At method level, more surrounding context barely changed Assertion Roulette (94.8-96.2%), and Dependent Test stayed above 95% at every context level; only three context levels were tested.

## Sources
- notes/items/arxiv-org-abs-2410-10628.md: RQ3, TestBench benchmark

## History
- 2026-11-16 b55: created, from the test-smell census note
