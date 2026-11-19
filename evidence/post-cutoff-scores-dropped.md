---
name: Scores dropped on problems released after a model's cutoff
kind: finding
attached_to:
  - {to: benchmark-contamination, as: evidence+}
  - {to: plan-benchmark-retirement, as: evidence+}
---
On a dated code benchmark, scores dropped on problems released after a model's training cutoff (for example DeepSeek after August 2023), and models strong on HumanEval did poorly, read as contamination and overfitting.

## Sources
- notes/items/gh-livecodebench-livecodebench.md: LiveCodeBench paper and README; no per-problem probe of whether a model saw a problem

## History
- 2026-11-17 b77: created from LiveCodeBench
- 2026-11-19 b168: attached to plan-benchmark-retirement as evidence+ (promotion pass): scores fell on items released after a model's cutoff, so an ageing set overstates newer models
