---
name: At Meta, an offline reaction score backtested against live A/B tests tracked them at Pearson 0.95, but the authors warn other signals differ
kind: finding
attached_to:
  - {to: stage-harness-change-live, as: mixed}
---
For candidate chat models, the mean predicted Love Reaction score on a fixed 10k-prompt set correlated at Pearson 0.95 with Love Reaction changes in live A/B tests; the authors caution other signals differ, and optimizing against it exploited surface features.

## Sources
- sources/web/arxiv-2505-14946.md: a chat engagement reaction, not task correctness; the paper is inconsistent about how many candidates were compared

## History
- 2026-11-24 b189: created from Meta's online-feedback reward paper, against stage-harness-change-live
