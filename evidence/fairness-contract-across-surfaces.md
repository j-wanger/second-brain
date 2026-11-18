---
name: Hold a fairness contract when comparing agent surfaces
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
When comparing two tool surfaces, fix and disclose the same tasks, model, turn, token and time budgets, a checksummed corpus, one prompt preamble, one fixed tool-result cap and a deterministic tool-schema order.

## Sources
- sources/repos/basicmachines-co__basic-memory.md: benchmarks.md and loop.py, TOOL_RESULT_MAX_CHARS = 8_000; the wall clock is re-checked between tool dispatches (unmeasured)

## History
- 2026-11-17 b116: created from the Basic Memory repo note
