---
name: Hand-off tickets named the blocker but left out progress
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
In 3,149 judged hand-off tickets, blocker, request and resume condition were complete in over 99%, but progress (done work, remaining work, verification status) was partial in 35.7%, causing 97.3% of partial ratings.

## Sources
- notes/items/arxiv-org-abs-2610-31895.md: ImpasseBench Section 5; rated by a model judge

## History
- 2026-11-16 b13: created from ImpasseBench
