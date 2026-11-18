---
name: Compare each targeted task with the same model's untargeted output
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
To measure one added piece of context, compare every task given it with the same model's output on the same task without it, so the difference is that one element.

## Sources
- notes/items/arxiv-org-abs-2406-04531.md: TESTEVAL sections 3.3 and 3.4, the target as the one added element
- sources/repos/langchain-ai__skills-benchmarks.md: every treatment is compared with a CONTROL arm that has no skills, on the same tasks and agent; no results shipped

## History
- 2026-11-17 b78: created from TESTEVAL
- 2026-11-18 b137: Sources line from the skills-benchmarks repo study
