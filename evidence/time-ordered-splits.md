---
name: Split history-based training and test data by time
kind: technique
attached_to:
  - {to: holdout-matches-the-claim, as: technique}
---
When a predictor learns from repository history, split training and evaluation data in time order, since a random split leaks later repository state into training.

## Sources
- notes/items/research-google-pubs-speculative-testing-at-google-with-transition-prediction.md: Section IV-B; the reason is stated, not measured

## History
- 2026-11-16 b40: created from Google's speculative testing paper
