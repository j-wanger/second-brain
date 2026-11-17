---
name: Plan switching plus repair beat self-debugging
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
With one model, plan exploration plus repair raised pass@1 on HumanEval from 67.7 (direct) and 78.1 (self-debugging) to 87.8, and on CodeContest-test from 6.1 and 11.5 to 15.2.

## Sources
- notes/items/arxiv-org-abs-2409-05001.md: Tables 2; GPT-3.5-era model, single-function benchmarks

## History
- 2026-11-16 b49: created from PairCoder
