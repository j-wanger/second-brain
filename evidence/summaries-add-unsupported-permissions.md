---
name: Self-written handoff summaries sometimes add permission rules the record lacks
kind: finding
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: evidence+}
  - {to: agent-writable-state-is-attack-surface, as: evidence-}
---
Self-written compaction summaries added unsupported restrictions in 1.2-2.4% of held-out cases and unsupported authorizations in 0.1-1.3%; the pre-specified replay testing whether the restrictions changed behaviour was null (p = 0.58).

## Sources
- notes/items/arxiv-org-abs-2611-06545.md: synthetic tool tasks with a permission ledger as ground truth

## History
- 2026-11-16 b43: created from When Do Summaries Become Instructions?
