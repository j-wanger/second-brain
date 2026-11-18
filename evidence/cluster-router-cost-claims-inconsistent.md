---
name: A cluster router's cost-at-quality claims, with a table that contradicts one
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence+}
---
A router picking a model per query cluster reported 90% of GPT-5-medium's performance at 63% lower cost and equal accuracy at 27% lower cost; its table's 51.56 average against 62.25 contradicts the claimed 7% gain at that setting.

## Sources
- sources/repos/ynulihao__LLMRouterBench.md: baselines/AvengersPro/README.md; 8 models, 6 benchmarks, trials not stated; the footnote labels look misassigned

## History
- 2026-11-18 b164: created from the LLMRouterBench repo study
