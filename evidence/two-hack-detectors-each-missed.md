---
name: A score heuristic and a transcript monitor each missed hacks
kind: finding
attached_to:
  - {to: keep-detectors-out-of-the-objective, as: evidence+}
---
On one validation set, an anomalous-score heuristic and a model transcript monitor both found 2 hacks; the monitor found 2 more and the heuristic 1 more, so either detector alone undercounts.

## Sources
- notes/items/metr-org-blog-2025-06-05-recent-reward-hacking.md: METR, Claude 3.5 Sonnet runs; small set, and the authors say the true total is likely higher

## History
- 2026-11-16 b24: created from METR's reward-hacking post
