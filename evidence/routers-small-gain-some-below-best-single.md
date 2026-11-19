---
name: Query routers gained little over the best single model, and some fell below it
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: mixed}
---
Across 10 methods routing each query to a model, the top ones gained up to 4% over the best single model and saved up to 31.7% of cost; some, including a commercial router, failed to beat the best single model.

## Sources
- sources/repos/ynulihao__LLMRouterBench.md: README; 13 flagship models on 10 datasets, full numbers only in figures and the paper; seeds and trials not stated

## History
- 2026-11-18 b164: created from the LLMRouterBench repo study
- 2026-11-18 x: attached both for and against match-compute-to-difficulty; now one mixed attachment (owner ruling: mixed type)
