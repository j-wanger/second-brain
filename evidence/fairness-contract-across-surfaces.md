---
name: "Disclose the conditions when comparing agent surfaces"
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
When comparing two tool surfaces, disclose tasks, model, budgets, corpus, prompt preamble, tool-result cap and schema order. Keep material conditions comparable, account for differences or qualify the conclusion; equal limits help efficiency claims.

## Sources
- sources/repos/basicmachines-co__basic-memory.md: benchmarks.md and loop.py, TOOL_RESULT_MAX_CHARS = 8_000; the wall clock is re-checked between tool dispatches (unmeasured)

## History
- 2026-11-17 b116: created from the Basic Memory repo note
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
