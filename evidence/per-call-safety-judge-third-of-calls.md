---
name: A model safety pass on every tool call was a third of all model calls
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
In one k=5 benchmark run inside an isolated jail, a model safety check on every tool call made up 34% of all model calls while deterministic guards did the protecting; a light mode keeps it for integration tools only.

## Sources
- sources/repos/razzant__ouroboros.md: devtools/benchmarks/terminal_bench/README.md; model, task count and effect on success not stated

## History
- 2026-11-18 b151: created from the Ouroboros repo study
