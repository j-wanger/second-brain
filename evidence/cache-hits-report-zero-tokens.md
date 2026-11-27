---
name: "A local response cache records zero usage on a hit"
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
A local response cache keyed on model, prompt and request options skips provider calls, so its hits can record zero usage. Provider prompt caching may still be billed; keep actual usage, estimates and cache costs distinct.

## Sources
- sources/repos/githubnext__llmorpheus.md: src/model/CachingModel.ts; read, not run

## History
- 2026-11-17 b128: created from the LLMorpheus repo study
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
