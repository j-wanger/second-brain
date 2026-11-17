---
name: An agent that read the repository writes the rubric; a judge applies it to each diff
kind: technique
attached_to:
  - {to: judge-criteria-over-judge-model, as: technique}
---
Before any candidate exists, an agent explores the repository and writes weighted rubric items over fixed axes; a judge seeing only problem, rubric and final diff scores each item 0 or 1, averaged by weight.

## Sources
- notes/items/arxiv-org-abs-2601-04171.md: section 3.1; axes File Change, Spec Alignment, Integrity, Runtime; an unparseable rubric scores 0

## History
- 2026-11-16 b50: created from Agentic Rubrics
