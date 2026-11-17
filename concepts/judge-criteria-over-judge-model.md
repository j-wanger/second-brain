---
name: A model judge is only as good as the criteria it is given
aliases: [rubric quality over judge strength]
kind: principle
parent: independent-verifier
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: checker-sees-intent-not-code, type: overlaps, why: "shared: what the checker's author is given decides how strong the check is; differs: that idea is about hiding the code, this one about specific criteria mattering more than the judge model"}
---
Applied to a model judge: specific, atomic criteria written with access to the task's context decide its accuracy and stability more than the judge model's strength. Spend the strong model on writing the criteria.

## Implementations
- notes/items/arxiv-org-abs-2601-04171.md: Agentic Rubrics: an agent reads the repository before the change and writes weighted, atomic rubric items; a cheap judge scores each 0 or 1 on the final diff

## History
- 2026-11-16 b50: created from Agentic Rubrics as a child of independent-verifier; no idea covered where a model judge's quality comes from
