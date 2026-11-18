---
name: A trace judge may mark a failure mode only if it can cite an example
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
Give one judge prompt the whole agent trace, every failure-mode definition and few-shot examples; ask yes or no per mode plus task success, and allow a mode only if the judge can give an example of it from the trace.

## Sources
- sources/repos/multi-agent-systems-failure-taxonomy__MAST.md: llm_judge_pipeline.ipynb, run with o1; nothing checks the cited example in code (unmeasured)

## History
- 2026-11-18 b143: created from the MAST repo study
