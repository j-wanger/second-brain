---
name: The memory that made every pass also leaked between members
kind: finding
attached_to:
  - {to: agent-reads-with-askers-access, as: evidence+}
---
A coding harness's built-in memory, present in every pass on memory tasks, also carried one member's facts to another in 8 of 48 trials; arms with that memory text cut had 0 leaks and 0 passes.

## Sources
- sources/repos/garrytan__g-harness-evals.md: docs/benchmarks/2026-11-06-prompt-archaeology-joint; dev, 12 tasks x 4 repetitions, one harness and model, descriptive safety count

## History
- 2026-11-17 b126: created from the g-harness-evals repo study
