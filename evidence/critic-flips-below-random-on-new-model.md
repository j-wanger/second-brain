---
name: A learned critic fell below random on a new backbone model
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
A success-only trace critic beat random selection on Sonnet 4.5 and fell below random on Opus 4.5, so an aid tuned on one model's runs may hurt on the next.

## Sources
- notes/items/arxiv-org-abs-2603-03800.md: Table 3

## History
- 2026-11-16 b13: created from the rubric-supervised critic paper
