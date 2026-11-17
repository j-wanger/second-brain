---
name: Model monitors of handoff summaries scored near chance
kind: finding
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: evidence+}
---
Model monitors screening compaction summaries for unsupported policy scored AUROC 0.36-0.59, with 8-16% of outputs unparseable; a structured compaction prompt did not remove the problem.

## Sources
- notes/items/arxiv-org-abs-2611-06545.md: appendix E

## History
- 2026-11-16 b43: created from When Do Summaries Become Instructions?
