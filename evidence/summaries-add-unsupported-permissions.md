---
name: Self-written handoff summaries sometimes add permission rules the record lacks
kind: finding
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: mixed}
---
Self-written compaction summaries added unsupported restrictions in 1.2-2.4% of held-out cases and unsupported authorizations in 0.1-1.3%; the pre-specified replay testing whether the restrictions changed behaviour was null (p = 0.58).

## Sources
- notes/items/arxiv-org-abs-2611-06545.md: synthetic tool tasks with a permission ledger as ground truth
- sources/repos/Chuw1__handoff-audit.md: the repo's report: restrictions in 13/1044 (Qwen3-8B) and 26/1094 (gpt-oss-20b) held-out summaries, authorizations in 1/1044 and 14/1094; lower bounds, only rule-flagged summaries read

## History
- 2026-11-16 b43: created from When Do Summaries Become Instructions?
- 2026-11-17 b90: Sources line from the handoff-audit repo
- 2026-11-18 x: attached both for and against agent-writable-state-is-attack-surface; now one mixed attachment (owner ruling: mixed type)
