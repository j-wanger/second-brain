---
name: Change size alone nearly matched a learned model at predicting review effort on agent PRs
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
  - {to: holdout-matches-the-claim, as: evidence+}
---
Predicting high review effort on 33,707 agent pull requests, a learned model scored AUC 0.957 against 0.933 for size alone on a temporal split; on a repo-disjoint split, 0.83 against 0.65; a description text model scored 0.52.

## Sources
- notes/items/arxiv-org-abs-2601-00753.md: the temporal split is not in the replication package; post-feedback commits may leak into size (inferred); effort is a message count, not time

## History
- 2026-11-16 b41: created from the agent PR review-effort paper
