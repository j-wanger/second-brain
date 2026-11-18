---
name: Seeing an earlier agent's edits doubled overwrites of them
kind: finding
attached_to:
  - {to: share-full-traces-between-agents, as: evidence-}
  - {to: shared-work-view-carries-coordination, as: evidence-}
---
When a follow-up agent serving a different request was shown the earlier agent's edit history, overwrites of that work rose from 15% to 30%, and agents used git revert on it.

## Sources
- notes/items/arxiv-org-abs-2611-00314.md: ParallACT sequential scenarios with and without history

## History
- 2026-11-16 b52: created from ParallACT
- 2026-11-17 f-b120: also attached evidence- to shared-work-view-carries-coordination (verifier b120, log 16803): seeing another agent's work did not by itself coordinate
