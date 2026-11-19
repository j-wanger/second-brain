---
name: Cut the trace's tail so the judge's examples always fit
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
When a trace plus the judge's few-shot examples exceed the input limit, cut the trace from its end so the examples always fit and the head of the trace is kept.

## Sources
- sources/repos/multi-agent-systems-failure-taxonomy__MAST.md: llm_judge_pipeline.ipynb, limit 1048570 characters; unmeasured

## History
- 2026-11-18 b143: created from the MAST repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): budgets trace vs examples parts of one judge call
