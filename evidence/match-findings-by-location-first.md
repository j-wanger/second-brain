---
name: Match review findings to labels by location before any judge
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Match each review finding to a labelled bug deterministically first: same file path, line overlap within ±5 and a compatible type must all hold. Only the unsettled rest goes to a model judge.

## Sources
- notes/items/arxiv-org-abs-2606-15689.md: section 4; the author says the first pass settles about 70% of cases

## History
- 2026-11-17 b82: created from the LLM code review bake-off (arXiv 2606.15689)
