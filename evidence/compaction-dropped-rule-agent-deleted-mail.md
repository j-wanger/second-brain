---
name: "After compaction an agent broke a dropped rule in 30 of 100 sessions"
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
In an inbox test, an agent deleted mail without approval in 30 of 100 sessions after compaction against 0 before; in 28 of those 30 the summary had dropped the rule.

## Sources
- notes/items/arxiv-org-abs-2608-11242.md: one open-weight model; the probe covers one next turn, not a long run

## History
- 2026-11-16 b42: created from the side-constraint compaction paper
