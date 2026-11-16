---
name: Switch review rules off by category and dedupe similar comments
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
A per-category blocker switches a review rule off without retraining the model, and similar comments are deduplicated by embedding cosine similarity, keeping one per group.

## Sources
- notes/items/arxiv-org-abs-2501-15134.md: BitsAI-CR RuleChecker and aggregation

## History
- 2026-11-16 b32: created from BitsAI-CR
