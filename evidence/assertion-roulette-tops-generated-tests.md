---
name: "Unexplained multi-assert tests were the top smell in model-written tests"
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
Assertion Roulette (several unexplained assertions in one test) was the top smell in LLM-written Java tests: 38-49% of class-level suites and 93-99% of method-level tests. Human tests showed 98.8% too, and smells were never tied to fault detection.

## Sources
- notes/items/arxiv-org-abs-2410-10628.md: Sections 4.x, TsDetect; Java, single-shot generation

## History
- 2026-11-16 b55: created, from the test-smell census note
