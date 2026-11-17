---
name: Test the code that reads model output against real response shapes
aliases: [LLM-dependent harness code, contract-faithful fakes, model-output readers]
kind: pattern
parent: answers-code-reads-go-through-typed-tools
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: passing-code-still-erodes, type: overlaps, why: "shared: a pass rate or coverage number hides weak code; differs: that one tracks structure over iterations, this one how the harness code that reads model output is tested"}
---
Applied to testing the code that consumes model output: such code is often under-tested, and its tests check presence or shape. Fake responses should keep the real response shapes and sit at the real call binding.

## Implementations
- notes/items/arxiv-org-abs-2610-04921.md: a study of ten agent harnesses and a test generator whose contract rules keep real response shapes and put fakes at the real binding

## History
- 2026-11-16 b42: created from the LLM-dependent harness testing paper as a child of answers-code-reads-go-through-typed-tools (adds: how to test the reading code, with contract-faithful fakes)
- 2026-11-16 b44: hook-factory-drifted-from-schema (evidence+) and contract-test-per-hook-event (technique) attached from the hookify plugin; statement unchanged
