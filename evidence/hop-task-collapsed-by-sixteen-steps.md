---
name: A hop-following tool task collapsed by sixteen steps
kind: finding
attached_to:
  - {to: success-decays-with-horizon, as: evidence+}
---
On a ReAct task following a hidden chain one hop at a time, every model fell to 0.33 success or less by H=16; Qwen2.5-72B went 1.00, 1.00, 0.87, 0.13 across horizons.

## Sources
- notes/items/arxiv-org-abs-2609-01660.md: 15 trials per cell, so intervals are wide; older models

## History
- 2026-11-17 b77: created from the long-horizon degradation paper
